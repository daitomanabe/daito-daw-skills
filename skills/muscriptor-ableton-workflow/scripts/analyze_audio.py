#!/usr/bin/env python3
"""Run one MuScriptor model once and derive all transcription artifacts.

Written against muscriptor 0.4.0 (beat grid detection, prelude forcing).
"""

import argparse
import dataclasses
import json
import os
import sys
import time
import wave
from collections import Counter
from importlib import metadata
from pathlib import Path

PLACEHOLDER_BPM = 120.0


def parse_args():
    parser = argparse.ArgumentParser(
        description="Transcribe audio with one MuScriptor model (small, medium or large)."
    )
    parser.add_argument("audio", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--model", choices=("small", "medium", "large"), default="medium")
    parser.add_argument(
        "--device",
        help="cuda, cuda:N or mps (never cpu). Default: cuda when available, else mps.",
    )
    parser.add_argument(
        "--bpm",
        type=float,
        help="Reference tempo. Default: the tempo MuScriptor detects from the audio.",
    )
    parser.add_argument("--beats-per-bar", type=int, help="Override the detected meter (n/4).")
    parser.add_argument(
        "--first-downbeat",
        type=float,
        help="Seconds of a bar line in the audio, instead of the detected first downbeat.",
    )
    parser.add_argument(
        "--beat-scale",
        type=float,
        default=1.0,
        help="2 when the detected tempo is half what it should be, 0.5 when double.",
    )
    parser.add_argument(
        "--instruments",
        help="Comma-separated instrument groups to allow (see `muscriptor list-instruments`).",
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        help="Chunks per forward pass. Default 1; values > 1 need --no-prelude-forcing.",
    )
    parser.add_argument(
        "--no-prelude-forcing",
        action="store_true",
        help="Allow batching at the cost of quality at the 5 s chunk boundaries.",
    )
    return parser.parse_args()


def audio_duration(path):
    if path.suffix.casefold() in (".wav", ".wave"):
        with wave.open(str(path), "rb") as handle:
            return handle.getnframes() / handle.getframerate()
    try:
        import soundfile as sf
    except ImportError as error:
        raise RuntimeError("soundfile is required for non-WAV input") from error
    return sf.info(path).duration


def use_cached_weights(size):
    """Skip Hugging Face's revision check (about 70 s a run) for cached weights.

    huggingface_hub reads HF_HUB_OFFLINE when imported, so call this before importing
    it. HF_HUB_OFFLINE=0 keeps the check, to pick up new weights.
    """
    if os.environ.get("HF_HUB_OFFLINE"):
        return
    cache = Path(os.environ.get("XDG_CACHE_HOME") or "~/.cache")
    home = Path(os.environ.get("HF_HOME") or cache / "huggingface")
    hub = Path(os.environ.get("HF_HUB_CACHE") or home / "hub").expanduser()
    weights = hub / f"models--MuScriptor--muscriptor-{size}"
    try:
        snapshot = weights / "snapshots" / (weights / "refs" / "main").read_text().strip()
    except OSError:
        return
    if (snapshot / "model.safetensors").exists() and (snapshot / "config.json").exists():
        os.environ["HF_HUB_OFFLINE"] = "1"
        print(
            f"MuScriptor: {size} weights cached; running offline "
            "(HF_HUB_OFFLINE=0 checks for new ones)",
            file=sys.stderr,
        )


def main():
    args = parse_args()
    if args.device is not None and not (args.device.startswith("cuda") or args.device == "mps"):
        raise SystemExit("MuScriptor requires a GPU (cuda or mps); CPU is not allowed")
    if args.bpm is not None and args.bpm <= 0:
        raise SystemExit("--bpm must be positive")
    prelude_forcing = not args.no_prelude_forcing
    if prelude_forcing and args.batch_size not in (None, 1):
        raise SystemExit("--batch-size > 1 requires --no-prelude-forcing")

    use_cached_weights(args.model)

    import torch
    if args.device is None:
        args.device = "cuda" if torch.cuda.is_available() else "mps"
    if args.device == "mps":
        if not torch.backends.mps.is_available():
            raise SystemExit("--device mps needs Apple Silicon with MPS available")
    elif not torch.cuda.is_available():
        raise SystemExit("MuScriptor requires an available CUDA device")

    from muscriptor.events import NoteEndEvent, NoteStartEvent, ProgressEvent
    from muscriptor.tokenizer.mt3 import resolve_instrument_names
    from muscriptor.transcription_model import TranscriptionModel
    from muscriptor.utils.midi import ExportOptions, resolve_grid

    audio = args.audio.expanduser().resolve()
    output_dir = args.output_dir.expanduser().resolve()
    if not audio.is_file():
        raise SystemExit(f"Audio file not found: {audio}")
    instruments = None
    if args.instruments:
        try:
            instruments = resolve_instrument_names(
                [name for name in args.instruments.split(",") if name.strip()]
            )
        except ValueError as error:
            raise SystemExit(f"--instruments: {error}") from error
    # The same corrections the CLI applies; ExportOptions validates beat_scale.
    try:
        export = ExportOptions(
            bpm=args.bpm,
            beats_per_bar=args.beats_per_bar,
            first_downbeat=args.first_downbeat,
            beat_scale=args.beat_scale,
        )
    except ValueError as error:
        raise SystemExit(str(error)) from error
    output_dir.mkdir(parents=True, exist_ok=True)

    source_duration = audio_duration(audio)
    started = time.monotonic()
    model = TranscriptionModel.load_model(args.model, device=args.device)
    detected = model.detect_beat_grid_for(audio, "best-effort")
    events = list(
        model.transcribe(
            audio,
            instruments=instruments,
            batch_size=args.batch_size,
            prelude_forcing=prelude_forcing,
        )
    )
    elapsed = time.monotonic() - started

    musical_events = [event for event in events if not isinstance(event, ProgressEvent)]
    onsets = [event.start_time for event in musical_events if isinstance(event, NoteStartEvent)]
    if detected is not None:
        detected = detected.with_onset_delay(onsets)

    # transcription.mid comes from MuScriptor's own writer (as `muscriptor transcribe`):
    # time signature, tempo map when the tempo is unsteady, onset delay removed and
    # bar lines on the detected downbeats, so its tick 0 is not 0 s of the audio.
    (output_dir / "transcription.mid").write_bytes(
        model.events_to_midi_bytes(iter(events), beat_grid=detected, export=export)
    )
    tempo_known = detected is not None or args.bpm is not None
    grid = resolve_grid(detected, export, onsets) if tempo_known else None
    if args.bpm is not None:
        tempo_source = "given"
    elif detected is not None:
        tempo_source = "detected"
    else:
        tempo_source = "placeholder"
    bpm = grid.bpm if grid else PLACEHOLDER_BPM
    beats_per_bar = (grid.beats_per_bar if grid else None) or 4

    # notes.json keeps the model's absolute seconds; beat and bar count from 0 s of
    # the audio at the reference tempo, which is the grid build_als.py lays out.
    starts = {
        event.index: event
        for event in musical_events
        if isinstance(event, NoteStartEvent)
    }
    ends = {
        event.start_event_index: event
        for event in musical_events
        if isinstance(event, NoteEndEvent)
    }
    seconds_per_beat = 60.0 / bpm
    notes = []
    for index, start in sorted(starts.items(), key=lambda item: item[1].start_time):
        end = ends.get(index)
        end_time = end.end_time if end else start.start_time + 0.01
        end_time = max(start.start_time + 0.01, end_time)
        beat_zero = start.start_time / seconds_per_beat
        notes.append(
            {
                "index": index,
                "instrument": start.instrument,
                "pitch": start.pitch,
                "start_time": round(start.start_time, 6),
                "end_time": round(end_time, 6),
                "duration": round(end_time - start.start_time, 6),
                "beat": round(beat_zero + 1.0, 6),
                "bar": int(beat_zero // beats_per_bar) + 1,
                "beat_in_bar": round((beat_zero % beats_per_bar) + 1.0, 6),
            }
        )

    raw_events = []
    for event in musical_events:
        if isinstance(event, NoteStartEvent):
            raw_events.append({"type": "start", **dataclasses.asdict(event)})
        elif isinstance(event, NoteEndEvent):
            raw_events.append(
                {
                    "type": "end",
                    "end_time": event.end_time,
                    "start_event_index": event.start_event_index,
                }
            )

    instrument_counts = Counter(note["instrument"] for note in notes)
    detected_end = max((note["end_time"] for note in notes), default=0.0)
    summary = {
        "source": str(audio),
        "muscriptor_version": metadata.version("muscriptor"),
        "model": args.model,
        "device": args.device,
        "bpm": round(bpm, 3),
        "meter": f"{beats_per_bar}/4",
        "tempo": {
            "source": tempo_source,
            "detected_bpm": round(detected.bpm, 3) if detected else None,
            "detected_beats_per_bar": detected.beats_per_bar if detected else None,
            "first_downbeat_seconds": round(grid.first_downbeat, 6) if grid else None,
            "steady": grid.steady if grid else None,
            "onset_delay_seconds": round(grid.onset_delay, 6) if grid else None,
            "beat_subdivision": grid.beat_subdivision if grid else None,
        },
        "instruments_constraint": instruments,
        "batch_size": args.batch_size or 1,
        "prelude_forcing": prelude_forcing,
        "audio_duration_seconds": round(source_duration, 6),
        "last_detected_event_seconds": round(detected_end, 6),
        "detected_timeline_coverage_percent": round(
            min(detected_end / source_duration, 1.0) * 100, 3
        ) if source_duration else 0.0,
        "estimated_bars": round(source_duration / seconds_per_beat / beats_per_bar, 3),
        "note_count": len(notes),
        "instrument_counts": dict(instrument_counts.most_common()),
        "pitch_min": min((note["pitch"] for note in notes), default=None),
        "pitch_max": max((note["pitch"] for note in notes), default=None),
        "inference_seconds_including_model_load": round(elapsed, 3),
    }
    for name, payload in (
        ("events.json", raw_events),
        ("notes.json", notes),
        ("summary.json", summary),
    ):
        (output_dir / name).write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
