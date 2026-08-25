def parse_score(raw: str) -> int:
    return int(raw)


def build_report(values: list[str]) -> list[int]:
    return [parse_score(value) for value in values]


build_report(["90", "68", "80"])
