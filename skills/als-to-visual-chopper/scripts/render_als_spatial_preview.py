#!/usr/bin/env python3
from __future__ import annotations

import argparse
import gzip
import json
import math
import subprocess
import wave
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass
from pathlib import Path

import cv2
import numpy as np

@dataclass
class Event:
    index: int
    clip_id: str
    arr_beat_start: float
    arr_beat_end: float
    arr_time_start: float
    arr_time_end: float
    src_time_start: float
    src_time_end: float
    video_time_start: float
    duration: float
    role: str


def value(element: ET.Element, path: str, default: str | None = None) -> str | None:
    found = element.find(path)
    if found is None:
        return default
    return found.attrib.get("Value", default)


def float_value(element: ET.Element, path: str, default: float = 0.0) -> float:
    raw = value(element, path)
    return float(raw) if raw not in (None, "") else default


def parse_als(als_path: Path) -> tuple[float, Path, list[tuple[float, float, float, float, str]]]:
    with gzip.open(als_path, "rb") as source:
        root = ET.parse(source).getroot()
    live_set = root.find("./LiveSet")
    if live_set is None:
        raise ValueError("Expected a Live Set")
    main_track = live_set.find("./MainTrack")
    if main_track is None:
        main_track = live_set.find("./MasterTrack")
    if main_track is None:
        raise ValueError("Main Track was not found")

    mixer_tempo = "./DeviceChain/Mixer/Tempo"
    tempo = float_value(main_track, f"{mixer_tempo}/Manual")
    tempo_target = main_track.find(f"{mixer_tempo}/AutomationTarget")
    if tempo_target is not None:
        target_id = tempo_target.get("Id")
        for envelope in main_track.findall(".//AutomationEnvelope"):
            if value(envelope, "./EnvelopeTarget/PointeeId") == target_id:
                for event in envelope.findall("./Automation/Events/*"):
                    if not math.isclose(float(event.get("Value", tempo)), tempo):
                        raise ValueError("Tempo changes require an explicit source-time mapping")
    if not math.isfinite(tempo) or tempo <= 0:
        raise ValueError("Expected a positive, constant tempo")

    audio_track = live_set.find("./Tracks/AudioTrack")
    if audio_track is None:
        raise ValueError("No Audio Track was found")
    if value(audio_track, "./DeviceChain/Mixer/Speaker/Manual") == "false":
        raise ValueError("The first Audio Track is muted")

    clips = []
    samples = set()
    events_path = "./DeviceChain/MainSequencer/Sample/ArrangerAutomation/Events/AudioClip"
    for clip in audio_track.findall(events_path):
        if value(clip, "./Disabled") == "true":
            continue
        if value(clip, "./IsWarped") != "false" or value(clip, "./Loop/LoopOn") == "true":
            raise ValueError("Bake warped or looping slices before rendering this preview")
        source_start = float_value(clip, "./Loop/LoopStart") + float_value(clip, "./Loop/StartRelative")
        source_end = float_value(clip, "./Loop/LoopEnd")
        start = float_value(clip, "./CurrentStart")
        end = float_value(clip, "./CurrentEnd")
        if not (0 <= start < end < math.inf and 0 <= source_start < source_end < math.inf):
            raise ValueError("Expected positive clip ranges and nonnegative start times")
        relative = value(clip, "./SampleRef/FileRef/RelativePath")
        absolute = value(clip, "./SampleRef/FileRef/Path")
        if relative:
            sample_path = (als_path.parent / relative).resolve()
        elif absolute:
            sample_path = Path(absolute)
        else:
            raise ValueError("A sample path is missing")
        if not sample_path.is_file():
            raise ValueError(f"Sample referenced by ALS was not found: {sample_path}")
        samples.add(sample_path)
        clips.append((start, end, source_start, source_end, clip.get("Id", "")))

    if not clips or len(samples) != 1:
        raise ValueError("Expected nonempty Arrangement clips that share one WAV")
    clips.sort()
    if any(previous[1] > current[0] + 1e-9 for previous, current in zip(clips, clips[1:])):
        raise ValueError("Overlapping clips require a Live render")
    return tempo, next(iter(samples)), clips


def get_video_duration(video_path: Path) -> float:
    result = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(video_path),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    return float(result.stdout.strip())


def event_role(
    source_start: float,
    duration: float,
    previous: Event | None,
    repeated: bool,
    seconds_per_beat: float,
) -> str:
    if repeated:
        return "motif_repeat"
    if duration <= seconds_per_beat / 2:
        return "micro_chop"
    if previous is not None and source_start < previous.src_time_start:
        return "time_reorder"
    if duration >= seconds_per_beat * 4:
        return "long_breath"
    return "release"


def build_events(
    clips: list[tuple[float, float, float, float, str]],
    tempo: float,
    audio_duration: float,
    video_duration: float,
) -> list[Event]:
    sec_per_beat = 60.0 / tempo
    scale = video_duration / audio_duration
    events: list[Event] = []
    source_positions = set()
    for index, (arr_beat_start, arr_beat_end, src_start, src_end, clip_id) in enumerate(
        clips, 1
    ):
        duration = (arr_beat_end - arr_beat_start) * sec_per_beat
        if src_start + duration > min(src_end, audio_duration) + 0.001:
            raise ValueError("A clip expects more media than its playable source range")
        source_key = round(src_start, 4)
        role = event_role(
            src_start, duration, events[-1] if events else None, source_key in source_positions, sec_per_beat
        )
        source_positions.add(source_key)
        mapped_video_start = min(
            max(0.0, src_start * scale),
            max(0.0, video_duration - duration - 1.0 / 30.0),
        )
        events.append(
            Event(
                index=index,
                clip_id=clip_id,
                arr_beat_start=arr_beat_start,
                arr_beat_end=arr_beat_end,
                arr_time_start=arr_beat_start * sec_per_beat,
                arr_time_end=arr_beat_end * sec_per_beat,
                src_time_start=src_start,
                src_time_end=src_end,
                video_time_start=mapped_video_start,
                duration=duration,
                role=role,
            )
        )
    return events


def read_wav(path: Path) -> tuple[int, np.ndarray]:
    with wave.open(str(path), "rb") as wav:
        channels = wav.getnchannels()
        sample_rate = wav.getframerate()
        sample_width = wav.getsampwidth()
        frames = wav.getnframes()
        raw = wav.readframes(frames)
    if sample_width != 2:
        raise RuntimeError(f"Only 16-bit PCM WAV is supported, got width={sample_width}")
    audio = np.frombuffer(raw, dtype="<i2").reshape(-1, channels)
    return sample_rate, audio


def write_wav(path: Path, sample_rate: int, audio: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    clipped = np.clip(audio, -32768, 32767).astype("<i2")
    with wave.open(str(path), "wb") as wav:
        wav.setnchannels(clipped.shape[1])
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        wav.writeframes(clipped.tobytes())


def render_audio(events: list[Event], sample_path: Path, output_path: Path) -> None:
    sample_rate, audio = read_wav(sample_path)
    arranged = np.zeros((round(events[-1].arr_time_end * sample_rate), audio.shape[1]), dtype=audio.dtype)
    for event in events:
        source_start = round(event.src_time_start * sample_rate)
        target_start = round(event.arr_time_start * sample_rate)
        target_end = round(event.arr_time_end * sample_rate)
        target = arranged[target_start:target_end]
        source = audio[source_start:source_start + len(target)]
        target[:len(source)] = source
    write_wav(output_path, sample_rate, arranged)


def crop_zoom(frame: np.ndarray, zoom: float, x_bias: float = 0.5, y_bias: float = 0.5) -> np.ndarray:
    if zoom <= 1.001:
        return frame
    height, width = frame.shape[:2]
    crop_w = max(2, int(width / zoom))
    crop_h = max(2, int(height / zoom))
    x = int((width - crop_w) * np.clip(x_bias, 0.0, 1.0))
    y = int((height - crop_h) * np.clip(y_bias, 0.0, 1.0))
    cropped = frame[y : y + crop_h, x : x + crop_w]
    return cv2.resize(cropped, (width, height), interpolation=cv2.INTER_LINEAR)


def adjust(frame: np.ndarray, contrast: float = 1.0, brightness: float = 0.0, saturation: float = 1.0) -> np.ndarray:
    out = cv2.convertScaleAbs(frame, alpha=contrast, beta=brightness)
    if abs(saturation - 1.0) > 0.001:
        hsv = cv2.cvtColor(out, cv2.COLOR_BGR2HSV).astype(np.float32)
        hsv[:, :, 1] = np.clip(hsv[:, :, 1] * saturation, 0, 255)
        out = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    return out


def channel_shift(frame: np.ndarray, amount: int) -> np.ndarray:
    if amount == 0:
        return frame
    b, g, r = cv2.split(frame)
    b = np.roll(b, amount, axis=1)
    r = np.roll(r, -amount, axis=1)
    return cv2.merge([b, g, r])


def stylize_frame(
    frame: np.ndarray,
    event: Event,
    local_t: float,
    previous: np.ndarray | None,
) -> np.ndarray:
    phase = local_t / max(event.duration, 1e-6)
    idx = event.index

    if event.role == "motif_repeat":
        zoom = 1.0 + 0.035 * ((idx - 1) % 5)
        out = crop_zoom(frame, zoom, 0.5 + 0.04 * math.sin(idx), 0.48)
        out = adjust(out, contrast=1.02 + idx * 0.02, saturation=0.95 + idx * 0.04)
    elif event.role == "micro_chop":
        out = crop_zoom(frame, 1.12 + 0.04 * ((idx - 5) % 3), (idx % 3) / 2, 0.55)
        if idx % 2 == 0:
            out = cv2.flip(out, 1)
        out = adjust(out, contrast=1.18, brightness=8 if idx % 2 else -6, saturation=1.28)
    elif event.role == "time_reorder":
        out = crop_zoom(frame, 1.08 + 0.02 * math.sin(idx), 0.35 + 0.12 * (idx % 4), 0.52)
        out = channel_shift(out, 4 + (idx % 4) * 2)
        out = adjust(out, contrast=1.08, saturation=1.12)
    elif event.role == "long_breath":
        out = crop_zoom(frame, 1.04, 0.5, 0.5)
        out = cv2.GaussianBlur(out, (0, 0), 0.6)
        out = adjust(out, contrast=0.98, brightness=4, saturation=1.05)
    else:
        out = crop_zoom(frame, 1.04 - 0.025 * phase, 0.5, 0.5)
        out = adjust(out, contrast=1.02, brightness=2, saturation=1.18)
        if previous is not None:
            out = cv2.addWeighted(out, 0.78, previous, 0.22, 0)

    if previous is not None and event.role in {"micro_chop", "time_reorder"}:
        out = cv2.addWeighted(out, 0.88, previous, 0.12, 0)
    return out


def render_video(events: list[Event], video_path: Path, output_path: Path, fps: int = 30) -> None:
    capture = cv2.VideoCapture(str(video_path))
    if not capture.isOpened():
        raise RuntimeError(f"Could not open video: {video_path}")

    width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_duration = events[-1].arr_time_end
    frame_count = int(round(total_duration * fps))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    writer = cv2.VideoWriter(
        str(output_path),
        cv2.VideoWriter_fourcc(*"mp4v"),
        fps,
        (width, height),
    )
    if not writer.isOpened():
        raise RuntimeError(f"Could not open video writer: {output_path}")

    event_idx = 0
    previous: np.ndarray | None = None
    last_frame: np.ndarray | None = None
    for frame_index in range(frame_count):
        t = frame_index / fps
        while event_idx + 1 < len(events) and t >= events[event_idx].arr_time_end - 1e-9:
            event_idx += 1
        event = events[event_idx]
        if t < event.arr_time_start:
            writer.write(np.zeros((height, width, 3), dtype=np.uint8))
            previous = None
            continue
        local_t = t - event.arr_time_start
        source_t = event.video_time_start + local_t

        capture.set(cv2.CAP_PROP_POS_MSEC, source_t * 1000.0)
        ok, frame = capture.read()
        if not ok:
            if last_frame is None:
                raise RuntimeError(f"Could not read video frame at {source_t:.3f}s")
            frame = last_frame.copy()
        if frame.shape[1] != width or frame.shape[0] != height:
            frame = cv2.resize(frame, (width, height), interpolation=cv2.INTER_LINEAR)
        last_frame = frame.copy()

        styled = stylize_frame(frame, event, local_t, previous)
        writer.write(styled)
        previous = styled

    writer.release()
    capture.release()


def mux_video_audio(video_path: Path, audio_path: Path, output_path: Path) -> None:
    subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-y",
            "-i",
            str(video_path),
            "-i",
            str(audio_path),
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "18",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-movflags",
            "+faststart",
            "-shortest",
            str(output_path),
        ],
        check=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--als", type=Path, required=True)
    parser.add_argument("--video", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--fps", type=int, default=25)
    args = parser.parse_args()
    if args.fps <= 0:
        parser.error("--fps must be positive")

    if args.output is None:
        video_stem = args.video.stem.replace(" ", "-")
        output_dir = args.als.parent / "outputs"
        args.output = output_dir / f"{args.als.stem}-{video_stem}-spatial-preview.mp4"

    tempo, sample_path, clips = parse_als(args.als)
    audio_duration = get_video_duration(sample_path)
    video_duration = get_video_duration(args.video)
    events = build_events(clips, tempo, audio_duration, video_duration)

    output_dir = args.output.parent
    output_dir.mkdir(parents=True, exist_ok=True)
    events_path = output_dir / f"{args.output.stem}.events.json"
    audio_path = output_dir / f"{args.output.stem}.arranged-audio.wav"
    temp_video_path = output_dir / f"{args.output.stem}.silent-temp.mp4"

    events_path.write_text(
        json.dumps(
            {
                "als": str(args.als),
                "source_video": str(args.video),
                "source_audio": str(sample_path),
                "tempo_bpm": tempo,
                "audio_duration": audio_duration,
                "video_duration": video_duration,
                "output_duration": events[-1].arr_time_end,
                "events": [asdict(event) for event in events],
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    render_audio(events, sample_path, audio_path)
    render_video(events, args.video, temp_video_path, fps=args.fps)
    mux_video_audio(temp_video_path, audio_path, args.output)
    temp_video_path.unlink(missing_ok=True)

    print(args.output)
    print(events_path)
    print(audio_path)


if __name__ == "__main__":
    main()
