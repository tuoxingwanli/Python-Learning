from dataclasses import dataclass

@dataclass(frozen=True)
class ScoreReport:
    count: int
    average: float | None