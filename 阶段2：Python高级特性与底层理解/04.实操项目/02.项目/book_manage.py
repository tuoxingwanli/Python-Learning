class Book:
    def __init__(self, title: str, author: str, pages: int) -> None:
        if not title.strip() or not author.strip():
            raise ValueError("书名和作者不能为空")
        if not isinstance(pages, int) or isinstance(pages, bool) or pages <= 0:
            raise ValueError("页数必须是正整数")
        self.title = title.strip()
        self.author = author.strip()
        self.pages = pages

    def __repr__(self) -> str:
        return(
            f"Book(title={self.title!r}, author={self.author!r}, "
            f"pages={self.pages!r})"
        )

    def __str__(self) -> str:
        return f"{self.title} —— {self.author}"

    def __len__(self) -> int:
        return self.pages


book = Book("Python之道", "作者乙", 320)
assert str(book) == "Python之道 —— 作者乙"
assert repr(book) == "Book(title='Python之道', author='作者乙', pages=320)"
assert len(book) == 320
