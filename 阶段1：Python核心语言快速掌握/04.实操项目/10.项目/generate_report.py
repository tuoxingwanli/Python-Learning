# generate_report.py

import argparse
import sys
from pathlib import Path

from score_app.parsing import parse_scores
from score_app.presentation import render_markdown
from score_app.service import build_report


def generate_report_file(
    input_path: Path,
    output_path: Path,
) -> None:
    """读取成绩文件并生成 Markdown 报告。"""
    with input_path.open(
        mode="r",
        encoding="utf-8",
    ) as file:
        scores = parse_scores(file)

    report = build_report(scores)
    markdown = render_markdown(report)

    output_path.write_text(
        markdown + "\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="调用 score_app 生成 Markdown 成绩报告"
    )

    parser.add_argument(
        "input_path",
        type=Path,
        help="输入成绩文件路径",
    )

    parser.add_argument(
        "output_path",
        type=Path,
        nargs="?",
        default=Path("成绩报告.md"),
        help="输出 Markdown 文件路径，默认是 成绩报告.md",
    )

    args = parser.parse_args()

    try:
        generate_report_file(
            input_path=args.input_path,
            output_path=args.output_path,
        )
    except (OSError, ValueError) as error:
        print(f"生成失败：{error}", file=sys.stderr)
        return 1

    print(f"生成成功：{args.output_path.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())