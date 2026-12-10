#!/usr/bin/env python3
"""Build a fixed-tempo comparison Set from MuScriptor's absolute-time notes."""

import argparse
import gzip
import json
import math
import sys
from collections import defaultdict
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bpm", type=float, required=True)
    parser.add_argument("--analysis", action="append", required=True, metavar="LABEL=NOTES_JSON")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument(
        "--generator-dir",
        type=Path,
        default=Path(__file__).resolve().parents[2] / "als-generator" / "references",
        help="Directory containing the companion als_generator.py",
    )
    args = parser.parse_args()
    if not math.isfinite(args.bpm) or args.bpm <= 0:
        parser.error("--bpm must be positive and finite")
    if args.output.suffix.lower() != ".als" or args.output.exists():
        parser.error("--output must be a new .als file")
    if not (args.generator_dir / "als_generator.py").is_file():
        parser.error("install the als-generator skill or set --generator-dir")

    sys.path.insert(0, str(args.generator_dir))
    from als_generator import ALSGenerator

    generator = ALSGenerator(tempo=args.bpm)
    seconds_to_beats = args.bpm / 60.0
    labels = set()
    for analysis in args.analysis:
        label, sep, input_path = analysis.partition("=")
        if not sep or not label.strip() or label.casefold() in labels:
            parser.error("each --analysis needs a distinct LABEL=NOTES_JSON")
        labels.add(label.casefold())
        by_instrument = defaultdict(list)
        for note in json.loads(Path(input_path).read_text(encoding="utf-8")):
            pitch = note["pitch"]
            start = note["start_time"]
            end = note["end_time"]
            if type(pitch) is not int or not 0 <= pitch <= 127:
                parser.error(f"invalid MIDI pitch in {input_path}")
            if not (math.isfinite(start) and math.isfinite(end) and 0 <= start < end):
                parser.error(f"invalid time range in {input_path}")
            by_instrument[note["instrument"]].append(
                (pitch, start * seconds_to_beats, (end - start) * seconds_to_beats, 90)
            )

        for instrument, notes in sorted(by_instrument.items()):
            name = f"{label} - {instrument}"
            length = max(start + duration for _, start, duration, _ in notes)
            track = generator.add_midi_track(name)
            generator.add_clip(track, 0, math.ceil(length), name, notes=notes, loop=False)

    if not generator.tracks:
        parser.error("the supplied analyses contain no notes")
    payload = gzip.compress(generator.build_xml().encode("utf-8"), mtime=0)
    with args.output.open("xb") as output:
        output.write(payload)
    print(f"{args.output} contains {len(generator.tracks)} MIDI tracks")


if __name__ == "__main__":
    main()
