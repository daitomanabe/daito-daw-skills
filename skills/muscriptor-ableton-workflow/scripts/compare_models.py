#!/usr/bin/env python3
"""Compare Medium and Large note streams without treating either as truth."""

import argparse
import csv
import json
import statistics
from collections import Counter, defaultdict
from pathlib import Path


def grouped(notes, fields):
    result = defaultdict(list)
    for note in notes:
        result[tuple(note[field] for field in fields)].append(note)
    for values in result.values():
        values.sort(key=lambda note: note["start_time"])
    return result


def match(notes_a, notes_b, fields, tolerance):
    ga, gb = grouped(notes_a, fields), grouped(notes_b, fields)
    pairs, unmatched_a, unmatched_b = [], [], []
    for key in sorted(set(ga) | set(gb), key=str):
        a, b = ga.get(key, []), gb.get(key, [])
        i = j = 0
        while i < len(a) and j < len(b):
            delta = b[j]["start_time"] - a[i]["start_time"]
            if abs(delta) <= tolerance:
                pairs.append((a[i], b[j]))
                i += 1
                j += 1
            elif delta < -tolerance:
                unmatched_b.append(b[j])
                j += 1
            else:
                unmatched_a.append(a[i])
                i += 1
        unmatched_a.extend(a[i:])
        unmatched_b.extend(b[j:])
    return pairs, unmatched_a, unmatched_b


def percent(part, total):
    return round(part / total * 100, 2) if total else 0.0


def main():
    parser = argparse.ArgumentParser(description="Compare MuScriptor model outputs.")
    parser.add_argument("medium_dir", type=Path)
    parser.add_argument("large_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--source")
    parser.add_argument("--tolerance-ms", type=float, default=50.0)
    args = parser.parse_args()
    tolerance = args.tolerance_ms / 1000.0
    out = args.output_dir.expanduser().resolve()
    out.mkdir(parents=True, exist_ok=True)

    medium_dir = args.medium_dir.expanduser().resolve()
    large_dir = args.large_dir.expanduser().resolve()
    medium = json.loads((medium_dir / "notes.json").read_text())
    large = json.loads((large_dir / "notes.json").read_text())
    medium_summary = json.loads((medium_dir / "summary.json").read_text())
    large_summary = json.loads((large_dir / "summary.json").read_text())

    strict_pairs, _, _ = match(medium, large, ("instrument", "pitch"), tolerance)
    pitch_pairs, medium_only, large_only = match(medium, large, ("pitch",), tolerance)
    medium_counts = Counter(note["instrument"] for note in medium)
    large_counts = Counter(note["instrument"] for note in large)
    instruments = sorted(set(medium_counts) | set(large_counts))
    rows = [
        {
            "instrument": instrument,
            "medium": medium_counts[instrument],
            "large": large_counts[instrument],
            "delta": large_counts[instrument] - medium_counts[instrument],
        }
        for instrument in instruments
    ]
    transitions = Counter((a["instrument"], b["instrument"]) for a, b in pitch_pairs)
    same_labels = sum(a["instrument"] == b["instrument"] for a, b in pitch_pairs)
    offsets = [b["start_time"] - a["start_time"] for a, b in pitch_pairs]
    comparison = {
        "source": args.source or medium_summary.get("source"),
        "matching_onset_tolerance_seconds": tolerance,
        "medium": medium_summary,
        "large": large_summary,
        "large_minus_medium_notes": len(large) - len(medium),
        "pitch_and_onset_matches_ignoring_instrument": len(pitch_pairs),
        "pitch_and_onset_medium_coverage_percent": percent(len(pitch_pairs), len(medium)),
        "pitch_and_onset_large_coverage_percent": percent(len(pitch_pairs), len(large)),
        "strict_instrument_pitch_onset_matches": len(strict_pairs),
        "strict_medium_coverage_percent": percent(len(strict_pairs), len(medium)),
        "strict_large_coverage_percent": percent(len(strict_pairs), len(large)),
        "matched_pitch_events_with_same_instrument_label": same_labels,
        "matched_pitch_events_relabelled": len(pitch_pairs) - same_labels,
        "matched_onset_offset_median_ms": round(statistics.median(offsets) * 1000, 3) if offsets else None,
        "matched_onset_absolute_error_mean_ms": round(statistics.mean(abs(x) for x in offsets) * 1000, 3) if offsets else None,
        "medium_only_after_pitch_onset_match": len(medium_only),
        "large_only_after_pitch_onset_match": len(large_only),
        "instrument_count_comparison": rows,
        "top_label_transitions_for_matched_pitch_events": [
            {"medium": a, "large": b, "count": count}
            for (a, b), count in transitions.most_common(20)
        ],
    }
    (out / "comparison.json").write_text(
        json.dumps(comparison, ensure_ascii=False, indent=2) + "\n"
    )
    with (out / "instrument-counts.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=("instrument", "medium", "large", "delta"))
        writer.writeheader()
        writer.writerows(rows)
    with (out / "label-transitions.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(("medium_label", "large_label", "matched_pitch_onset_count"))
        for (medium_label, large_label), count in transitions.most_common():
            writer.writerow((medium_label, large_label, count))

    count_lines = "\n".join(
        f"- {row['instrument']}: Medium {row['medium']} / Large {row['large']} / delta {row['delta']:+d}"
        for row in sorted(rows, key=lambda row: -max(row["medium"], row["large"]))
    )
    report = f"""# MuScriptor Medium vs Large comparison

- Source: `{comparison['source']}`
- Medium: {len(medium)} notes
- Large: {len(large)} notes
- Large delta: {len(large) - len(medium):+d} notes
- Match tolerance: plus/minus {args.tolerance_ms:g} ms

## Agreement

- Same pitch and onset, ignoring instrument: {len(pitch_pairs)}
- Coverage: {percent(len(pitch_pairs), len(medium)):.2f}% of Medium / {percent(len(pitch_pairs), len(large)):.2f}% of Large
- Same instrument, pitch, and onset: {len(strict_pairs)}
- Relabelled among pitch/onset matches: {len(pitch_pairs) - same_labels}

The models can agree on timing and pitch while disagreeing on instrument identity. Treat Large as an alternative interpretation, not automatically as ground truth.

## Instrument counts

{count_lines}
"""
    (out / "comparison.md").write_text(report, encoding="utf-8")
    print(json.dumps(comparison, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
