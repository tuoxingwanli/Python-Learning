def join_text(*parts: str, separator: str = "") -> str:
    return separator.join(parts)

print(join_text("python", "CLI", "Guide", separator=" | "))

