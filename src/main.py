from __future__ import annotations

import csv
import sys
from pathlib import Path
from statistics import mean, median


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_PATH = PROJECT_ROOT / "output" / "results.csv"
SUMMARY_FIELDS = [
    "column",
    "count",
    "mean",
    "median",
    "min",
    "max",
]


def find_csv_file(data_dir: Path) -> Path:
    csv_files = sorted(data_dir.glob("*.csv"))
    if not data_dir.exists():
        raise FileNotFoundError(f"Data directory does not exist: {data_dir}")
    if not csv_files:
        raise FileNotFoundError(f"No CSV files found in: {data_dir}")
    return csv_files[0]


def load_rows(csv_path: Path) -> list[dict[str, str]]:
    with csv_path.open("r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        if not reader.fieldnames:
            raise ValueError(f"CSV file has no header row: {csv_path}")
        return list(reader)


def parse_numeric_columns(rows: list[dict[str, str]]) -> dict[str, list[float]]:
    if not rows:
        return {}

    numeric_columns: dict[str, list[float]] = {}

    for column in rows[0]:
        values: list[float] = []
        is_numeric = True

        for row in rows:
            raw_value = (row.get(column) or "").strip()
            if raw_value == "":
                continue
            try:
                values.append(float(raw_value))
            except ValueError:
                is_numeric = False
                break

        if is_numeric and values:
            numeric_columns[column] = values

    return numeric_columns


def build_summary(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    summary_rows: list[dict[str, str]] = []

    for column, values in parse_numeric_columns(rows).items():
        summary_rows.append(
            {
                "column": column,
                "count": str(len(values)),
                "mean": f"{mean(values):.6f}",
                "median": f"{median(values):.6f}",
                "min": f"{min(values):.6f}",
                "max": f"{max(values):.6f}",
            }
        )

    return summary_rows


def print_summary(summary_rows: list[dict[str, str]]) -> None:
    if not summary_rows:
        print("No numeric columns found to summarize.")
        return

    print("Summary statistics:")
    for row in summary_rows:
        print(
            f"- {row['column']}: count={row['count']}, mean={row['mean']}, "
            f"median={row['median']}, min={row['min']}, max={row['max']}"
        )


def write_summary(summary_rows: list[dict[str, str]], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=SUMMARY_FIELDS)
        writer.writeheader()
        writer.writerows(summary_rows)


def main() -> None:
    try:
        csv_path = find_csv_file(DATA_DIR)
    except FileNotFoundError as error:
        print(f"Error: {error}", file=sys.stderr)
        raise SystemExit(1) from error

    rows = load_rows(csv_path)
    summary_rows = build_summary(rows)

    print(f"Loaded {len(rows)} rows from {csv_path}")
    print_summary(summary_rows)
    write_summary(summary_rows, OUTPUT_PATH)
    print(f"Saved summary to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
