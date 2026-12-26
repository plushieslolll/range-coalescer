"""Merge overlapping or adjacent inclusive integer ranges. Enter two space-separated endpoints per line."""
import argparse
import json
import sys


def transform(text):
    pairs = sorted(tuple(map(int, line.split())) for line in text.splitlines() if line.strip())
    merged = []
    for start, end in pairs:
        if end < start:
            raise ValueError("Reversed endpoints")
        if merged and start <= merged[-1][1] + 1:
            merged[-1][1] = max(end, merged[-1][1])
        else:
            merged.append([start, end])
    return merged


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=argparse.FileType("r", encoding="utf-8"),
                        default=sys.stdin, help="UTF-8 file (default: stdin)")
    args = parser.parse_args()
    try:
        result = transform(args.file.read())
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, TypeError, KeyError, OSError, OverflowError) as exc:
        parser.error(str(exc))
