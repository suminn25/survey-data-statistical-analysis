"""File paths are relative to this project, independent of the working directory."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_csv(name):
    with (ROOT / 'data' / name).open(encoding='utf-8-sig', newline='') as source:
        return list(csv.DictReader(source))


def write_csv(name, headers, rows):
    path = ROOT / 'results' / name
    path.parent.mkdir(exist_ok=True)
    with path.open('w', encoding='utf-8-sig', newline='') as target:
        writer = csv.writer(target)
        writer.writerow(headers)
        writer.writerows(rows)
