import keyword

names = [
    "user_name",
    "2fa_enabled",
    "class",
    "class_",
    "total-price",
    "_cache",
    "match",
    "学生数",
]

for name in names:
    print(
        name,
        f"identifier={name.isidentifier()}",
        f"keyword={keyword.iskeyword(name)}",
        f"soft_keyword={keyword.issoftkeyword(name)}",
    )
