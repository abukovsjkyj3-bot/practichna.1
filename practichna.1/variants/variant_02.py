"""
Практична робота. Варіант 02.
Визначення типу трикутника.
"""
import math


def _parse_side(value: str) -> float:
    cleaned = value.strip().replace(",", ".")
    return float(cleaned)


def solve(a_str: str, b_str: str, c_str: str) -> str:
    """
    Визначає тип трикутника та повертає відформатований рядок.
    """
    try:
        a = _parse_side(a_str)
        b = _parse_side(b_str)
        c = _parse_side(c_str)
    except (ValueError, AttributeError):
        return "Помилка: некоректні вхідні дані"

    if not (math.isfinite(a) and math.isfinite(b) and math.isfinite(c)):
        return "Помилка: некоректні вхідні дані"

    if a <= 0 or b <= 0 or c <= 0:
        return "Помилка: сторони мають бути додатними"

    if a + b <= c or a + c <= b or b + c <= a:
        return "Помилка: трикутник не існує"

    if a == b == c:
        triangle_type = "Рівносторонній"
    elif a == b or a == c or b == c:
        triangle_type = "Рівнобедрений"
    else:
        triangle_type = "Різносторонній"

    sides = sorted([a, b, c])
    is_right = math.isclose(
        sides[0] ** 2 + sides[1] ** 2,
        sides[2] ** 2,
        rel_tol=1e-9,
        abs_tol=1e-9,
    )
    right_label = "Так" if is_right else "Ні"

    return f"Тип: {triangle_type}, Прямокутний: {right_label}"


if __name__ == "__main__":
    a = input("Введіть першу сторону: ")
    b = input("Введіть другу сторону: ")
    c = input("Введіть третю сторону: ")
    print(solve(a, b, c))
