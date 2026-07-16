"""Expression parser using the Shunting Yard algorithm.

Converts infix arithmetic expressions (e.g. '3+5×2') into
Reverse Polish Notation (RPN) for stack-based evaluation.
Supports +, -, ×, ÷, unary minus, and percentage.
"""


class ExpressionParser:
    """Converts infix expressions to RPN for the CalculatorEngine."""

    PRECEDENCE = {'_': 3, '×': 2, '÷': 2, '*': 2, '/': 2, '+': 1, '-': 1}

    @classmethod
    def tokenize(cls, expression: str) -> list:
        """Split an expression string into tokens (numbers, operators, markers)."""
        tokens = []
        i = 0
        expr = expression.replace('*', '×').replace('/', '÷')

        while i < len(expr):
            c = expr[i]

            # Number (integer or decimal starting with digit or '.')
            if c.isdigit() or (c == '.' and i + 1 < len(expr) and expr[i + 1].isdigit()):
                j = i
                dot_seen = False
                while j < len(expr) and (
                    expr[j].isdigit() or (expr[j] == '.' and not dot_seen)
                ):
                    if expr[j] == '.':
                        dot_seen = True
                    j += 1
                tokens.append(expr[i:j])
                i = j

            # Operators (including unary minus detection)
            elif c in '+-×÷':
                if c == '-' and (i == 0 or expr[i - 1] in '+-×÷*/'):
                    tokens.append('_')  # unary-minus marker
                else:
                    tokens.append(c)
                i += 1

            # Standalone tokens
            elif c in '.%':
                tokens.append(c)
                i += 1

            else:
                i += 1

        return tokens

    @classmethod
    def to_rpn(cls, tokens: list) -> list:
        """Convert infix token list to Reverse Polish Notation.

        Uses the Shunting Yard algorithm. Unary minus ('_') is treated
        as a right-associative operator with maximum precedence.
        """
        output = []
        op_stack = []

        for t in tokens:
            if t == '_':
                # Right-associative unary operator
                while (
                    op_stack
                    and op_stack[-1] != '('
                    and cls.PRECEDENCE.get(op_stack[-1], 0) > cls.PRECEDENCE[t]
                ):
                    output.append(op_stack.pop())
                op_stack.append(t)

            elif t in cls.PRECEDENCE:
                # Binary operator: left-associative (>=)
                while (
                    op_stack
                    and op_stack[-1] != '('
                    and cls.PRECEDENCE.get(op_stack[-1], 0) >= cls.PRECEDENCE[t]
                ):
                    output.append(op_stack.pop())
                op_stack.append(t)

            elif t == '%':
                output.append(t)  # postfix percent kept for engine

            elif t == '.':
                output.append('0.')  # bare decimal → 0

            else:
                output.append(t)  # number

        while op_stack:
            output.append(op_stack.pop())

        return output

    @classmethod
    def parse(cls, expression: str) -> list:
        """Tokenize and convert to RPN in one call."""
        return cls.to_rpn(cls.tokenize(expression))
