from collections.abc import Iterable

def parse_scores(lines: Iterable[str]) -> list[int]:
    """把多行文本转换成合法的分数列表。"""
    scores: list[int] = []

    for line_number, line in enumerate(lines, start=1):
        text = line.strip()

        if not text:
            continue

        try:
            score = int(text)
        except ValueError as error:
            raise ValueError(
                f"第{line_number}行不是有效整数：{text!r}"
            ) from error

        if not 0<= score <= 100:
            raise ValueError(
                f"第{line_number}行的分数超出范围：{score}"
            )

        scores.append(score)

    return scores