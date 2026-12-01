from math_utils import add


def math_story(name: str, x: int, y: int) -> str:
    """name, x, y를 사용한 수학 스토리 문자열을 반환한다.

    조건:
    - name, x, y를 모두 사용한다.
    - 길이는 10자 이상이다.
    - 앞뒤 공백이 없다.
    """
    return (
        f"용사 {name}은(는) 슬라임 {x}마리와 고블린 {y}마리를 잡고 "
        f"경험치 {add(x, y) * 10}을 얻었다."
    )
