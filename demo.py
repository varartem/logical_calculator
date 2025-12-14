import sys
import os

# Добавляем текущую директорию в путь для импорта
sys.path.insert(0, os.path.dirname(__file__))

from logical_calculator import evaluate_logical_expression


def demo():
    """Демонстрация различных выражений."""
    print("=" * 40)

    # Примеры выражений
    examples = [
        ("A & B", {"A": True, "B": False}),
        ("A | B", {"A": True, "B": False}),
        ("A ^ B", {"A": True, "B": True}),
        ("!A", {"A": True}),
        ("A & (B | C)", {"A": True, "B": False, "C": True}),
        ("!A & (B ^ C)", {"A": False, "B": True, "C": False}),
        ("A & B | (C ^ D)", {"A": True, "B": True, "C": False, "D": True}),
    ]

    for expression, variables in examples:
        try:
            result = evaluate_logical_expression(expression, variables)
            print(f"{expression:<15} с {variables} = {result}")
        except Exception as e:
            print(f"{expression:<15} ошибка: {e}")

    # Для примера переберём все возможные значения для этого выражения, чтобы продемонстрировать работу алгоритма
    print("\nТаблица истинности для A & B | (C ^ D):")
    print("-" * 50)

    variables = ['A', 'B', 'C', 'D']
    expression = "A & B | (C ^ D)"

    # Заголовок таблицы
    header = " | ".join(variables) + " | Результат"
    print(header)
    print("-" * len(header))

    # Все комбинации значений
    for a in [False, True]:
        for b in [False, True]:
            for c in [False, True]:
                for d in [False, True]:
                    var_dict = {"A": a, "B": b, "C": c, "D": d}
                    result = evaluate_logical_expression(expression, var_dict)
                    values = [str(var_dict[v]).lower() for v in variables]
                    print(" | ".join(values) + f" | {str(result).lower()}")


if __name__ == "__main__":
    demo()
