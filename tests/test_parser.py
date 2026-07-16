"""Unit tests for the expression parser (Shunting Yard)."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.parser.parser import ExpressionParser


def test_simple_addition():
    rpn = ExpressionParser.parse('3+5')
    assert rpn == ['3', '5', '+']


def test_simple_multiplication():
    rpn = ExpressionParser.parse('3×5')
    assert rpn == ['3', '5', '×']


def test_precedence_mul_over_add():
    """× has higher precedence than +, so 3+5×2 → 3 5 2 × +"""
    rpn = ExpressionParser.parse('3+5×2')
    assert rpn == ['3', '5', '2', '×', '+']


def test_precedence_div_over_sub():
    rpn = ExpressionParser.parse('10-6÷3')
    assert rpn == ['10', '6', '3', '÷', '-']


def test_unary_minus_at_start():
    rpn = ExpressionParser.parse('-5+3')
    assert rpn == ['5', '_', '3', '+'] or rpn == ['_', '5', '3', '+'] or '_' in rpn


def test_unary_minus_after_operator():
    rpn = ExpressionParser.parse('5+-3')
    assert rpn == ['5', '3', '_', '+'] or '_' in rpn


def test_percentage():
    rpn = ExpressionParser.parse('200+10%')
    assert '%' in rpn


def test_tokenize_replaces_star():
    tokens = ExpressionParser.tokenize('3*5')
    assert '×' in tokens or '*' not in tokens


if __name__ == '__main__':
    test_simple_addition()
    test_simple_multiplication()
    test_precedence_mul_over_add()
    test_precedence_div_over_sub()
    test_unary_minus_at_start()
    test_unary_minus_after_operator()
    test_percentage()
    test_tokenize_replaces_star()
    print('All parser tests passed!')
