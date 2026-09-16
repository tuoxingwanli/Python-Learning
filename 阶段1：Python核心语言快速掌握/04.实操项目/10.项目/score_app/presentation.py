from .models import ScoreReport

def render_markdown(report: ScoreReport) -> str:
    """把成绩报告转换成 Markdown 文本。"""
    if report.average is None:
        average_text = "暂无数据"
    else:
        average_text = f"{report.average:.2f}"

    return "\n".join(
        [
            "# 成绩报告",
            "",
            f"- 人数：{report.count}",
            f"- 平均分：{average_text}",
        ]
    )