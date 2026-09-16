# ------------------------------
text = "Python学习"
encoded = text.encode("utf-8")

assert isinstance(text, str)
assert isinstance(encoded, bytes)
assert encoded.decode("utf-8") == text
print(len(text), len(encoded))

# ------------------------------
raw = "  Python,Testing,API"
parts = [part.strip().casefold() for part in raw.strip().split(",") ]
result = " | ".join(parts)

assert result == "python | testing | api"

# ------------------------------
name = "小林"
score = 91.256
print(f"{name:<8} {score:6.2f}")
print(f"debug: {score=}")
