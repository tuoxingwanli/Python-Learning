import pytest

from src.score_report import parse_scores


def test_parse_normal_scores() -> None:
    assert parse_scores(["90", "80", "100"]) == [90, 80, 100]


def test_strip_whitespace() -> None:
    assert parse_scores([" 90 ", "\t80\n"]) == [90, 80]


def test_skip_empty_lines() -> None:
    assert parse_scores(["90", "", "   ", "80"]) == [90, 80]


def test_accept_boundary_scores() -> None:
    assert parse_scores(["0", "100"]) == [0, 100]


def test_reject_score_below_zero() -> None:
    with pytest.raises(ValueError, match="第 2 行"):
        parse_scores(["80", "-1"])


def test_reject_score_above_one_hundred() -> None:
    with pytest.raises(ValueError, match="第 2 行"):
        parse_scores(["80", "101"])