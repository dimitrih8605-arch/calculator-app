"""Expression validation module.

Validates calculator expressions before evaluation.
Rejects: empty expressions, consecutive operators (except unary minus),
invalid decimals, divide-by-zero patterns, and trailing operators.
"""

import re


class Validator:
    """Validates calculator expressions against defined business rules."""

    MAX_RESULT = 1e15

    @classmethod
    def validate_expression(cls, expression: str) -> tuple:
        """
        Validate a calculator expression.

        Returns (is_valid, error_message).
        When valid, error_message is empty string.
        """
        if not expression or not expression.strip():
            return False, 'Invalid Expression'

        expr = expression.strip()

        # Reject leading invalid operators (allow minus for negative)
        if expr[0] in '+×÷*/':
            return False, 'Invalid Expression'

        # Reject trailing operators or decimal
        if expr[-1] in '+-×÷*/.':
            return False, 'Invalid Expression'

        # Reject consecutive operators (allow unary minus: +- or --)
        ops = set('+-×÷*/')
        for i in range(len(expr) - 1):
            if expr[i] in ops and expr[i + 1] in ops:
                if expr[i + 1] == '-':
                    continue
                return False, 'Invalid Expression'

        # Reject numbers with multiple decimal points
        for num in re.findall(r'[\d.]+', expr):
            if num.count('.') > 1:
                return False, 'Invalid Expression'

        # Reject obvious divide-by-zero: ÷0 or /0 at expression end or before operator
        ops = set('+-×÷*/')
        for i, c in enumerate(expr):
            if c in '÷/' and i + 1 < len(expr) and expr[i + 1] == '0':
                if i + 2 >= len(expr) or expr[i + 2] in ops:
                    return False, 'Cannot divide by zero'

        return True, ''
