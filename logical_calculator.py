from typing import Dict, List, Union


class LogicalCalculator:
    """Класс для вычисления логических выражений."""

    # Приоритеты операций (выше число - выше приоритет)
    PRIORITIES = {
        '!': 4,  # Not
        '&': 3,  # And
        '^': 2,  # Xor
        '|': 1,  # Or
        '(': 0,  # Левая скобка
    }

    def __init__(self):
        """Инициализация калькулятора."""
        self.operand_stack: List[bool] = []
        self.operator_stack: List[str] = []

    def _is_operand(self, token: str) -> bool:
        """Проверяет, является ли токен операндом (логической переменной)."""
        return token.isalpha() and len(token) == 1

    def _is_operator(self, token: str) -> bool:
        """Проверяет, является ли токен оператором."""
        return token in self.PRIORITIES

    def _apply_operation(self, operator: str) -> None:
        """Применяет операцию к операндам в стеке."""
        if operator == '!':
            # Унарная операция Not
            if not self.operand_stack:
                raise ValueError("Недостаточно операндов для операции NOT")
            operand = self.operand_stack.pop()
            result = not operand
        else:
            # Бинарные операции
            if len(self.operand_stack) < 2:
                raise ValueError(f"Недостаточно операндов для операции {operator}")

            right = self.operand_stack.pop()
            left = self.operand_stack.pop()

            if operator == '&':
                result = left and right
            elif operator == '|':
                result = left or right
            elif operator == '^':
                result = left != right  # XOR
            else:
                raise ValueError(f"Неизвестная операция: {operator}")

        self.operand_stack.append(result)

    def _tokenize(self, expression: str) -> List[str]:
        """Разбивает выражение на токены."""
        tokens = []
        i = 0

        while i < len(expression):
            char = expression[i]

            if char.isspace():
                i += 1
                continue

            if char in '()!&|^':
                tokens.append(char)
                i += 1
            elif char.isalpha():
                # Собираем имя переменной (одна буква)
                tokens.append(char)
                i += 1
            else:
                raise ValueError(f"Недопустимый символ: {char}")

        return tokens

    def evaluate(self, expression: str, variables: Dict[str, bool]) -> bool:
        """
        Вычисляет логическое выражение.
        """
        # Очищаем стеки
        self.operand_stack.clear()
        self.operator_stack.clear()

        tokens = self._tokenize(expression)

        i = 0
        while i < len(tokens):
            token = tokens[i]

            if self._is_operand(token):
                # Операнд - проверяем, что переменная определена
                if token not in variables:
                    raise ValueError(f"Неопределенная переменная: {token}")
                self.operand_stack.append(variables[token])

            elif token == '(':
                self.operator_stack.append(token)

            elif token == ')':
                # Выполняем операции до открывающей скобки
                while self.operator_stack and self.operator_stack[-1] != '(':
                    operator = self.operator_stack.pop()
                    self._apply_operation(operator)

                if not self.operator_stack or self.operator_stack[-1] != '(':
                    raise ValueError("Несбалансированные скобки")
                self.operator_stack.pop()  # Убираем '('

            elif self._is_operator(token):
                # Оператор - сравниваем приоритеты
                while (self.operator_stack and
                       self.operator_stack[-1] != '(' and
                       self.PRIORITIES[self.operator_stack[-1]] >= self.PRIORITIES[token]):
                    operator = self.operator_stack.pop()
                    self._apply_operation(operator)

                self.operator_stack.append(token)

            else:
                raise ValueError(f"Неизвестный токен: {token}")

            i += 1

        # Выполняем оставшиеся операции
        while self.operator_stack:
            operator = self.operator_stack.pop()
            if operator == '(':
                raise ValueError("Несбалансированные скобки")
            self._apply_operation(operator)

        if len(self.operand_stack) != 1:
            raise ValueError("Некорректное выражение")

        return self.operand_stack[0]


def evaluate_logical_expression(expression: str, variables: Dict[str, bool]) -> bool:
    calculator = LogicalCalculator()
    return calculator.evaluate(expression, variables)
