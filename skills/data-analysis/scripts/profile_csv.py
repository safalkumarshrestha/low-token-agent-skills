import csv
import json
import statistics
import sys
from collections import Counter


def is_float(val: str) -> bool:
    try:
        float(val)
        return True
    except ValueError:
        return False


def main() -> None:
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Usage: python3 profile_csv.py <file.csv>"}))
        sys.exit(1)

    path = sys.argv[1]
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        headers = reader.fieldnames or []

    profile = {"file": path, "row_count": len(rows), "columns": {}}
    for col in headers:
        vals = [r.get(col, "").strip() for r in rows]
        non_empty = [v for v in vals if v != ""]
        null_count = len(vals) - len(non_empty)
        nums = [float(v) for v in non_empty if is_float(v)]
        if non_empty and len(nums) == len(non_empty):
            profile["columns"][col] = {
                "type": "numeric",
                "nulls": null_count,
                "min": min(nums),
                "median": statistics.median(nums),
                "max": max(nums),
            }
        else:
            top = Counter(non_empty).most_common(3)
            profile["columns"][col] = {
                "type": "categorical",
                "nulls": null_count,
                "unique": len(set(non_empty)),
                "top_values": top,
            }

    print(json.dumps(profile, indent=2))


if __name__ == "__main__":
    main()
