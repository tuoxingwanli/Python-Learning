def summarize_scores(
    scores: list[float],
    *,
    passing_score: float = 60,
) -> tuple[int, int, float | None]:
    total_count = len(scores)
    passing_count = 0

    for score in scores:
        if score >= passing_score:
            passing_count += 1

    average = sum(scores) / total_count if scores else None
    return total_count, passing_count, average


def main() -> int:
    scores = [90.0, 55.0, 80.0, 60.0]
    total_count, passing_count, average = summarize_scores(scores)

    print(f"总数：{total_count}")
    print(f"及格：{passing_count}")
    if average is None:
        print("平均分：暂无")
    else:
        print(f"平均分：{average:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
