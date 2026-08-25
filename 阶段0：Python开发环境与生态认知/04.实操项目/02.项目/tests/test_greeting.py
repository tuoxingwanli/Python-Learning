from app.greeting import build_greeting

def test_build_greeting_with_name() -> None:
    assert build_greeting("小明") == "你好，小明！"

def test_build_greeting_with_empty_name() -> None:
    assert build_greeting("") == "你好，！"