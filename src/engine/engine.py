"""Calculation engine — evaluates RPN expressions with proper operator precedence.

No eval() is used. The engine receives tokens already converted to
Reverse Polish Notation by ExpressionParser and evaluates them on a
stack machine. Handles +, -, ×, ÷, unary minus, and %.
"""

from src.parser.parser import ExpressionParser


class CalculationError(Exception):
    """Raised when a calculation cannot be completed (division by zero,
    overflow, invalid expression, etc.)."""
    pass


class CalculatorEngine:
    """Performs arithmetic evaluation on pre-parsed RPN token lists."""

    @classmethod
    def evaluate(cls, expression: str) -> str:
        """Evaluate an infix expression string; return a display-ready result.

        Raises CalculationError on any invalid state.
        """
        rpn = ExpressionParser.parse(expression)
        return cls._eval_rpn(rpn)

    @classmethod
    def _eval_rpn(cls, tokens: list) -> str:
        """Evaluate a Reverse-Polish token list using a stack machine."""
        stack: list[float] = []

        for t in tokens:
            if t == '_':
                if not stack:
                    raise CalculationError('Invalid Expression')
                stack.append(-stack.pop())

            elif t == '%':
                if not stack:
                    raise CalculationError('Invalid Expression')
                stack.append(stack.pop() / 100.0)

            elif t in ('+', '-', '×', '÷'):
                if len(stack) < 2:
                    raise CalculationError('Invalid Expression')
                b = stack.pop()
                a = stack.pop()
                if t == '+':
                    stack.append(a + b)
                elif t == '-':
                    stack.append(a - b)
                elif t == '×':
                    stack.append(a * b)
                elif t == '÷':
                    if b == 0.0:
                        raise CalculationError('Cannot divide by zero')
                    stack.append(a / b)

            else:
                try:
                    stack.append(float(t))
                except ValueError:
                    raise CalculationError('Invalid Expression')

        if len(stack) != 1:
            raise CalculationError('Invalid Expression')

        result = stack[0]

        if abs(result) > 1e15:
            raise CalculationError('Number Too Large')

        return cls._format_result(result)

    @staticmethod
    def _format_result(value: float) -> str:
        """Format a float result for clean display."""
        if value == float('inf') or value == float('-inf'):
            raise CalculationError('Number Too Large')

        # Integer → plain string
        if value == int(value) and abs(value) < 1e15:
            return str(int(value))

        # Float → strip trailing zeros, cap decimal length
        formatted = f'{value:.10f}'.rstrip('0').rstrip('.')
        return formatted
