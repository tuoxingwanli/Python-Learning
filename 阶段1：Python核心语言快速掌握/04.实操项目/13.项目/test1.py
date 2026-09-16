def summarize_positive(samples:list[int]) -> tuple[int, int]:
    """统计遇到0之前的正整数"""
    total = 0
    count = 0

    for sample in samples:
        if sample == 0:
            break
        if sample < 0:
            continue
        total += sample
        count += 1

    return total, count

def main() -> int:
    samples = [10, -2, 20, 0, 30]
    total, count = summarize_positive(samples)
    print(f"总和：{total}")
    print(f"数量：{count}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())