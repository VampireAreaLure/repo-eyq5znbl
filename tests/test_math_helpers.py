"""Comprehensive tests for math_helpers module."""

import pytest

from src.utils.math_helpers import (
    add,
    divide,
    factorial,
    fibonacci,
    gcd,
    is_prime,
    lcm,
    multiply,
    power,
    subtract,
)


class TestBasicArithmetic:
    def test_add(self):
        assert add(2, 3) == 5
        assert add(-1, 1) == 0
        assert add(0, 0) == 0
        assert add(1.5, 2.5) == 4.0

    def test_subtract(self):
        assert subtract(5, 3) == 2
        assert subtract(0, 5) == -5
        assert subtract(3, 3) == 0

    def test_multiply(self):
        assert multiply(3, 4) == 12
        assert multiply(0, 5) == 0
        assert multiply(-2, 3) == -6

    def test_divide(self):
        assert divide(10, 2) == 5.0
        assert divide(7, 2) == 3.5
        assert divide(0, 5) == 0.0

    def test_divide_by_zero(self):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)

    def test_power(self):
        assert power(2, 3) == 8
        assert power(5, 0) == 1
        assert power(10, 1) == 10
        assert power(2, -1) == 0.5


class TestFactorial:
    def test_factorial_basic(self):
        assert factorial(0) == 1
        assert factorial(1) == 1
        assert factorial(5) == 120
        assert factorial(10) == 3628800

    def test_factorial_invalid(self):
        with pytest.raises(ValueError):
            factorial(-1)
        with pytest.raises(ValueError):
            factorial(1.5)
        with pytest.raises(ValueError):
            factorial("five")


class TestFibonacci:
    def test_fibonacci_basic(self):
        assert fibonacci(0) == 0
        assert fibonacci(1) == 1
        assert fibonacci(2) == 1
        assert fibonacci(10) == 55

    def test_fibonacci_invalid(self):
        with pytest.raises(ValueError):
            fibonacci(-1)
        with pytest.raises(ValueError):
            fibonacci(1.5)


class TestIsPrime:
    def test_primes(self):
        assert is_prime(2) is True
        assert is_prime(3) is True
        assert is_prime(7) is True
        assert is_prime(13) is True
        assert is_prime(97) is True

    def test_non_primes(self):
        assert is_prime(0) is False
        assert is_prime(1) is False
        assert is_prime(4) is False
        assert is_prime(9) is False
        assert is_prime(100) is False

    def test_negative_and_invalid(self):
        assert is_prime(-5) is False
        assert is_prime(1.5) is False


class TestGcdLcm:
    def test_gcd(self):
        assert gcd(12, 8) == 4
        assert gcd(7, 3) == 1
        assert gcd(0, 5) == 5
        assert gcd(-12, 8) == 4

    def test_lcm(self):
        assert lcm(4, 6) == 12
        assert lcm(3, 7) == 21
        assert lcm(0, 5) == 0
        assert lcm(5, 0) == 0
