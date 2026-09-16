from collections.abc import Sequence

from .models import ScoreReport

def build_report(scores: Sequence[int]) -> ScoreReport:
    """根据分数计算报告"""
    count = len(scores)

    if count == 0:
        return ScoreReport(count=0, average=None)

    average = sum(scores) / count

    return ScoreReport(
        count=count,
        average=average,
    )
