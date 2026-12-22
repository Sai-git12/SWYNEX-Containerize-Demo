import csv
import os
import sys
from pathlib import Path

INPUT_FILE = Path(os.getenv("INPUT_FILE", "data/practice-data.csv"))
OUTPUT_FILE = Path(os.getenv("OUTPUT_FILE", "output/processed-data.csv"))

REQUIRED_FIELDS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
]


def main():
    if not INPUT_FILE.exists():
        print(f"ERROR: Input file not found: {INPUT_FILE}")
        sys.exit(1)

    with INPUT_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != REQUIRED_FIELDS:
            print("ERROR: Invalid CSV columns")
            sys.exit(1)

        rows = list(reader)

    if not rows:
        print("ERROR: Input file is empty")
        sys.exit(1)

    for row in rows:
        if any(not row[field].strip() for field in REQUIRED_FIELDS):
            print("ERROR: Missing required value")
            sys.exit(1)

        try:
            duration = int(row["duration_seconds"])
        except ValueError:
            print("ERROR: Duration must be an integer")
            sys.exit(1)

        if duration < 0:
            print("ERROR: Duration cannot be negative")
            sys.exit(1)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=REQUIRED_FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"SUCCESS: Processed {len(rows)} records")
    print(f"Output saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
