import csv
from collections.abc import Iterator
from pathlib import Path

from itertools import islice

def iter_valid_scores(path: Path) -> Iterator[dict[str, object]]:
    with path.open("r", encoding="utf-8", 
                   newline="") as file:
        reader = csv.DictReader(file)
        for line_number, row in enumerate(reader, start=2):
            try:
                score = float(row["score"])
            except (KeyError, TypeError, ValueError):
                continue
            if 0<= score <= 100:
                yield{
                    "line": line_number,
                    "id": (row.get("id") or "").strip(),
                    "score": score,
                }

first_ten = list(islice(iter_valid_scores(Path("scores.csv")), 10))