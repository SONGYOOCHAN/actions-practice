from math_utils import add


def math_story(name: str, x: int, y: int) -> str:
    """name, x, y를 사용한 수학 스토리 문자열을 반환한다.

    조건:
    - name, x, y를 모두 사용한다.
    - 길이는 10자 이상이다.
    - 앞뒤 공백이 없다.
    """
    return (
        f"{name}이(가) 치킨 {x}마리를 시키자 친구가 {y}마리를 더 시켜서 "
        f"모두 {add(x, y)}마리가 되었다."
    )
