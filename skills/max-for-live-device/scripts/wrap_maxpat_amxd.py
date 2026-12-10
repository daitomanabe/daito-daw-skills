#!/usr/bin/env python3
"""Wrap a Max .maxpat JSON patcher into a simple Max for Live .amxd container."""

from __future__ import annotations

import argparse
import json
import struct
from pathlib import Path


def validate_maxpat(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    data = json.loads(text)
    if not isinstance(data, dict) or "patcher" not in data:
        raise ValueError(f"{path} does not contain a top-level 'patcher' object")
    return json.dumps(data, indent="\t", ensure_ascii=False)


def write_amxd(patch_json: str, output_path: Path) -> None:
    patch_bytes = patch_json.encode("utf-8") + b"\0"
    header = bytearray(32)
    header[0:4] = b"ampf"
    struct.pack_into("<I", header, 4, 4)
    header[8:12] = b"aaaa"
    header[12:16] = b"meta"
    struct.pack_into("<I", header, 16, 4)
    struct.pack_into("<I", header, 20, 0)
    header[24:28] = b"ptch"
    struct.pack_into("<I", header, 28, len(patch_bytes))
    output_path.write_bytes(bytes(header) + patch_bytes)


def check_amxd(path: Path) -> None:
    blob = path.read_bytes()
    if len(blob) < 32 or blob[0:4] != b"ampf":
        raise ValueError(f"{path} is not an ampf .amxd container")
    if blob[24:28] != b"ptch":
        raise ValueError(f"{path} does not contain a ptch chunk at the expected offset")
    size = struct.unpack_from("<I", blob, 28)[0]
    patch = blob[32 : 32 + size].rstrip(b"\0")
    data = json.loads(patch.decode("utf-8"))
    if "patcher" not in data:
        raise ValueError(f"{path} ptch chunk does not contain a top-level patcher")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Input .maxpat path")
    parser.add_argument("output", type=Path, help="Output .amxd path")
    parser.add_argument("--check", action="store_true", help="Check the written .amxd after wrapping")
    args = parser.parse_args()

    patch_json = validate_maxpat(args.input)
    write_amxd(patch_json, args.output)
    if args.check:
        check_amxd(args.output)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
