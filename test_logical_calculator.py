import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from logical_calculator import LogicalCalculator, evaluate_logical_expression


def test_basic_operations():
    """Тест базовых операций."""

    # Тест AND
    assert evaluate_logical_expression("A & B", {"A": True, "B": True}) == True
    assert evaluate_logical_expression("A & B", {"A": True, "B": False}) == False
    assert evaluate_logical_expression("A & B", {"A": False, "B": True}) == False
    assert evaluate_logical_expression("A & B", {"A": False, "B": False}) == False

    # Тест OR
    assert evaluate_logical_expression("A | B", {"A": True, "B": True}) == True
    assert evaluate_logical_expression("A | B", {"A": True, "B": False}) == True
    assert evaluate_logical_expression("A | B", {"A": False, "B": True}) == True
    assert evaluate_logical_expression("A | B", {"A": False, "B": False}) == False

    # Тест XOR
    assert evaluate_logical_expression("A ^ B", {"A": True, "B": True}) == False
    assert evaluate_logical_expression("A ^ B", {"A": True, "B": False}) == True
    assert evaluate_logical_expression("A ^ B", {"A": False, "B": True}) == True
    assert evaluate_logical_expression("A ^ B", {"A": False, "B": False}) == False

    # Тест NOT
    assert evaluate_logical_expression("!A", {"A": True}) == False
    assert evaluate_logical_expression("!A", {"A": False}) == True

    print("Базовые операции пройдены")


def test_precedence():
    """Тест приоритетов операций."""

    # NOT имеет высший приоритет
    assert evaluate_logical_expression("!A & B", {"A": False, "B": True}) == True  # (!False) & True = True & True = True
    assert evaluate_logical_expression("A & !B", {"A": True, "B": True}) == False  # True & (!True) = True & False = False

    # AND имеет приоритет над XOR
    assert evaluate_logical_expression("A & B ^ C", {"A": True, "B": True, "C": True}) == False  # (True & True) ^ True = True ^ True = False

    # XOR имеет приоритет над OR
    assert evaluate_logical_expression("A ^ B | C", {"A": True, "B": False, "C": False}) == True  # (True ^ False) | False = True | False = True

    # AND имеет приоритет над OR
    assert evaluate_logical_expression("A & B | C", {"A": True, "B": False, "C": True}) == True  # (True & False) | True = False | True = True

    print("Приоритеты операций пройдены")


def test_parentheses():
    """Тест выражений со скобками."""

    # Скобки меняют приоритет
    assert evaluate_logical_expression("(A | B) & C", {"A": False, "B": False, "C": True}) == False  # (False | False) & True = False & True = False
    assert evaluate_logical_expression("A | (B & C)", {"A": False, "B": True, "C": True}) == True   # False | (True & True) = False | True = True

    # Вложенные скобки
    assert evaluate_logical_expression("((A | B) & C)", {"A": True, "B": False, "C": True}) == True  # ((True | False) & True) = (True & True) = True

    # NOT со скобками
    assert evaluate_logical_expression("!(A | B)", {"A": True, "B": False}) == False  # !(True | False) = !True = False

    print("Скобки пройдены")


def test_complex_expressions():
    """Тест сложных выражений."""

    # Выражение из примера: A & B | (C ^ D)
    assert evaluate_logical_expression("A & B | (C ^ D)", {
        "A": True, "B": True, "C": False, "D": True
    }) == True  # (True & True) | (False ^ True) = True | True = True

    assert evaluate_logical_expression("A & B | (C ^ D)", {
        "A": False, "B": True, "C": True, "D": True
    }) == False  # (False & True) | (True ^ True) = False | False = False

    assert evaluate_logical_expression("!A & (B | !C) ^ D", {
        "A": False, "B": True, "C": True, "D": False
    }) == True  # (!False) & (True | !True) ^ False = True & (True | False) ^ False = True & True ^ False = True ^ False = True

    print("Сложные выражения пройдены")


def test_error_cases():
    """Тест случаев ошибок."""

    calculator = LogicalCalculator()

    # Несбалансированные скобки
    try:
        calculator.evaluate("(A | B", {"A": True, "B": False})
        assert False, "Должна быть ошибка несбалансированных скобок"
    except ValueError as e:
        assert "Несбалансированные скобки" in str(e)

    # Неопределенная переменная
    try:
        calculator.evaluate("A & B", {"A": True})
        assert False, "Должна быть ошибка неопределенной переменной"
    except ValueError as e:
        assert "Неопределенная переменная" in str(e)

    # Недопустимый символ
    try:
        calculator.evaluate("A + B", {"A": True, "B": False})
        assert False, "Должна быть ошибка недопустимого символа"
    except ValueError as e:
        assert "Недопустимый символ" in str(e)

    # Пустое выражение после операций
    try:
        calculator.evaluate("A &", {"A": True})
        assert False, "Должна быть ошибка недостатка операндов"
    except ValueError as e:
        assert "Недостаточно операндов" in str(e)

    print("Ошибки пройдены")


def main():
    """Запуск всех тестов."""

    try:
        test_basic_operations()
        test_precedence()
        test_parentheses()
        test_complex_expressions()
        test_error_cases()

        print("\nВсе тесты пройдены успешно!")

    except Exception as e:
        print(f"\nТест провален: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
