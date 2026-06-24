"""Tests for math_utils module."""

import pytest

from src.utils.math_utils import (
    clamp,
    factorial,
    fibonacci,
    gcd,
    is_prime,
    lcm,
    mean,
    median,
    moving_average,
    standard_deviation,
)


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_value(self):
        assert mean([42]) == 42.0

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 3, 5]) == 3

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            median([])


class TestClamp:
    def test_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_below_min(self):
        assert clamp(-1, 0, 10) == 0

    def test_above_max(self):
        assert clamp(15, 0, 10) == 10


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_positive(self):
        assert factorial(5) == 120

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            factorial(-1)

    def test_type_error(self):
        with pytest.raises(TypeError):
            factorial(3.5)


class TestStandardDeviation:
    def test_population(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert round(result, 4) == 2.0

    def test_sample(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9], population=False)
        assert round(result, 4) == 2.1381

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            standard_deviation([])

    def test_single_value_sample_raises(self):
        with pytest.raises(ValueError):
            standard_deviation([5], population=False)


class TestClampExtended:
    def test_invalid_range_raises(self):
        with pytest.raises(ValueError):
            clamp(5, 10, 0)


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_zero(self):
        assert gcd(5, 0) == 5
        assert gcd(0, 5) == 5

    def test_negative(self):
        assert gcd(-12, 8) == 4

    def test_type_error(self):
        with pytest.raises(TypeError):
            gcd(3.5, 2)


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_both_zero(self):
        assert lcm(0, 0) == 0

    def test_one_zero(self):
        assert lcm(5, 0) == 0


class TestIsPrime:
    def test_primes(self):
        for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]:
            assert is_prime(p) is True

    def test_non_primes(self):
        for n in [0, 1, 4, 6, 8, 9, 10, 15, 25]:
            assert is_prime(n) is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_prime(3.5)


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == []

    def test_one(self):
        assert fibonacci(1) == [0]

    def test_basic(self):
        assert fibonacci(7) == [0, 1, 1, 2, 3, 5, 8]

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            fibonacci(-1)

    def test_type_error(self):
        with pytest.raises(TypeError):
            fibonacci(3.5)


class TestMovingAverage:
    def test_basic(self):
        result = moving_average([1, 2, 3, 4, 5], 3)
        assert result[0] is None
        assert result[1] is None
        assert result[2] == 2.0
        assert result[3] == 3.0
        assert result[4] == 4.0

    def test_window_one(self):
        result = moving_average([10, 20, 30], 1)
        assert result == [10.0, 20.0, 30.0]

    def test_invalid_window_raises(self):
        with pytest.raises(ValueError):
            moving_average([1, 2], 0)

    def test_window_too_large_raises(self):
        with pytest.raises(ValueError):
            moving_average([1, 2], 5)
