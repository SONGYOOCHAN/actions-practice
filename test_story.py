from math_story import math_story


def test_story_length():
    assert len(math_story("철수", 3, 4)) >= 10


def test_story_content():
    story = math_story("영희", 2, 5)
    assert "영희" in story
    assert "2" in story
    assert "5" in story


def test_story_trim():
    story = math_story("민수", 1, 1)
    assert story == story.strip()
