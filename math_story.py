import os

from math_utils import add


def math_story(name: str, x: int, y: int) -> str:
    """name, x, y를 사용한 수학 스토리 문자열을 반환한다.

    조건:
    - name, x, y를 모두 사용한다.
    - 길이는 10자 이상이다.
    - 앞뒤 공백이 없다.
    """
    return (
        f"{name}은(는) 시험 전날 커피 {x}잔과 에너지드링크 {y}캔, "
        f"총 {add(x, y)}개를 마시고 밤을 새웠다."
    )
