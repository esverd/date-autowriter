from __future__ import annotations

from datetime import datetime, timedelta
from pathlib import Path

DATE_FORMAT = "%m/%d/%Y"
DATE_FORMAT_HINT = "MM/DD/YYYY"


def prompt_date(label: str) -> datetime.date:
    while True:
        raw = input(f"Enter {label} date ({DATE_FORMAT_HINT}): ").strip()
        try:
            return datetime.strptime(raw, DATE_FORMAT).date()
        except ValueError:
            print(f"Invalid date. Please use {DATE_FORMAT_HINT}.")


def output_filename(start_date: datetime.date, end_date: datetime.date) -> str:
    return f"completed-{start_date:%m%d%Y}-{end_date:%m%d%Y}.txt"


def generate_lines(start_date: datetime.date, end_date: datetime.date) -> list[str]:
    lines: list[str] = []
    current_date = start_date
    while current_date <= end_date:
        weekday = current_date.strftime("%A")
        lines.append(f"{weekday} {current_date.month}/{current_date.day}")
        current_date += timedelta(days=1)
    return lines


def write_output(path: Path, lines: list[str]) -> None:
    with path.open("w", encoding="utf-8") as handle:
        for line in lines:
            handle.write(f"{line}\n\n\n")


def main() -> None:
    start_date = prompt_date("start")
    end_date = prompt_date("end")
    while end_date < start_date:
        print("End date must be on or after the start date.")
        end_date = prompt_date("end")

    output_path = Path(output_filename(start_date, end_date))
    lines = generate_lines(start_date, end_date)
    write_output(output_path, lines)
    print(f"Wrote {len(lines)} dates to {output_path}.")


if __name__ == "__main__":
    main()
