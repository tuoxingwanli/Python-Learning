import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from .parsing import parse_scores
from .presentation import render_markdown
from .service import build_report

def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="读取成绩文件并生成成绩报告"
    )

    parser.add_argument(
        "input_path",
        type=Path,
        help="成绩文件路径，每行一个整数成绩",
    )

    parser.add_argument(
        "--format",
        dest="output_format",
        choices=("markdown",),
        default="markdown",
        help="输出格式，默认为 markdown"
    )

    return parser

def main(argv: Sequence[str] | None = None) -> int:
    parser = create_parser()
    args = parser.parse_args(argv)

    try:
        with args.input_path.open(
            mode="r",
            encoding="utf-8",
        ) as file:
            scores = parse_scores(file)

        report = build_report(scores)

        if args.output_format == "markdown":
            output = render_markdown(report)

    except(OSError, ValueError) as error:
        print(f"错误：{error}",file=sys.stderr)
        return 1

    print(output)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())