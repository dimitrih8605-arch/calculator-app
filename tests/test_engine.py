"""Unit tests for the calculation engine (no eval, RPN-based)."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.engine.engine import CalculatorEngine, CalculationError


def test_addition():
    assert CalculatorEngine.evaluate('3+5') == '8'


def test_subtraction():
    assert CalculatorEngine.evaluate('10-3') == '7'


def test_multiplication():
    assert CalculatorEngine.evaluate('4×5') == '20'


def test_division():
    assert CalculatorEngine.evaluate('10÷2') == '5'


def test_precedence_mul_before_add():
    """3 + 5 × 2 should equal 13, not 16."""
    assert CalculatorEngine.evaluate('3+5×2') == '13'


def test_precedence_div_before_sub():
    assert CalculatorEngine.evaluate('10-6÷3') == '8'


def test_negative_result():
    assert CalculatorEngine.evaluate('-5+3') == '-2'


def test_unary_minus():
    assert CalculatorEngine.evaluate('5+-3') == '2'


def test_decimal_result():
    assert CalculatorEngine.evaluate('5÷2') == '2.5'


def test_divide_by_zero():
    try:
        CalculatorEngine.evaluate('5÷0')
        assert False, 'Should have raised CalculationError'
    except CalculationError as e:
        assert 'Cannot divide by zero' in str(e)


def test_overflow():
    try:
        CalculatorEngine.evaluate('1000000000000000×10')
        assert False, 'Should have raised CalculationError'
    except CalculationError as e:
        assert 'Number Too Large' in str(e)


def test_chained_operations():
    assert CalculatorEngine.evaluate('2+3×4-6÷2') == '11'  # 2+12-3


def test_single_number():
    assert CalculatorEngine.evaluate('42') == '42'


def test_zero():
    assert CalculatorEngine.evaluate('0') == '0'


if __name__ == '__main__':
    test_addition()
    test_subtraction()
    test_multiplication()
    test_division()
    test_precedence_mul_before_add()
    test_precedence_div_before_sub()
    test_negative_result()
    test_unary_minus()
    test_decimal_result()
    test_divide_by_zero()
    test_overflow()
    test_chained_operations()
    test_single_number()
    test_zero()
    print('All engine tests passed!')
