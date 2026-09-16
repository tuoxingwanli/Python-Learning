def format_duration(seconds: object, *, show_seconds: bool = True) -> str:
    if not isinstance(seconds, int) or isinstance(seconds, bool):
        raise TypeError("seconds必须是整数")
    if seconds < 0:
        raise ValueError("seconds不能为负数")

    hours, remainder = divmod(seconds, 3600)
    minutes, remaining_seconds = divmod(remainder, 60)

    if show_seconds:
        return f"{hours:02d}:{minutes:02d}:{remaining_seconds:02d}"
    return f"{hours:02d}:{minutes:02d}"

assert format_duration(0) == "00:00:00"
assert format_duration(59) == "00:00:59"
assert format_duration(60) == "00:01:00"
assert format_duration(3661) == "01:01:01"
assert format_duration(3661, show_seconds=False) == "01:01"
