"""Unit tests for the validation module."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.validation.validation import Validator


def test_empty_expression():
    assert not Validator.validate_expression('')[0]
    assert not Validator.validate_expression('  ')[0]


def test_consecutive_operators():
    assert not Validator.validate_expression('5++3')[0]
    assert not Validator.validate_expression('5**3')[0]
    assert not Validator.validate_expression('5+×3')[0]


def test_unary_minus_allowed():
    assert Validator.validate_expression('-5+3')[0]
    assert Validator.validate_expression('5+-3')[0]


def test_invalid_decimals():
    assert not Validator.validate_expression('5.5.5')[0]
    assert not Validator.validate_expression('.1.2')[0]


def test_leading_operator_rejected():
    assert not Validator.validate_expression('+5')[0]
    assert not Validator.validate_expression('×5')[0]


def test_trailing_operator_rejected():
    assert not Validator.validate_expression('5+')[0]
    assert not Validator.validate_expression('5+3-')[0]
    assert not Validator.validate_expression('5.')[0]


def test_valid_expressions():
    assert Validator.validate_expression('5+3')[0]
    assert Validator.validate_expression('10.5×2')[0]
    assert Validator.validate_expression('100÷5')[0]
    assert Validator.validate_expression('0.5')[0]
    assert Validator.validate_expression('5')[0]


def test_divide_by_zero_pattern():
    assert not Validator.validate_expression('5÷0')[0]
    assert not Validator.validate_expression('5+3÷0')[0]


if __name__ == '__main__':
    test_empty_expression()
    test_consecutive_operators()
    test_unary_minus_allowed()
    test_invalid_decimals()
    test_leading_operator_rejected()
    test_trailing_operator_rejected()
    test_valid_expressions()
    test_divide_by_zero_pattern()
    print('All validation tests passed!')
