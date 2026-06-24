"""Mathematical utility functions."""

import math
from typing import List, Optional


def mean(numbers: List[float]) -> float:
    """Calculate the arithmetic mean of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot calculate mean of empty list")
    return sum(numbers) / len(numbers)


def median(numbers: List[float]) -> float:
    """Calculate the median of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot calculate median of empty list")
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return sorted_nums[mid]


def standard_deviation(numbers: List[float], population: bool = True) -> float:
    """Calculate the standard deviation of a list of numbers.

    Args:
        numbers: List of numeric values.
        population: If True, compute population std dev; otherwise sample std dev.
    """
    if not numbers:
        raise ValueError("Cannot calculate standard deviation of empty list")
    if len(numbers) == 1 and not population:
        raise ValueError("Sample standard deviation requires at least 2 values")
    avg = mean(numbers)
    squared_diffs = [(x - avg) ** 2 for x in numbers]
    divisor = len(numbers) if population else (len(numbers) - 1)
    return math.sqrt(sum(squared_diffs) / divisor)


def clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp a value between min_val and max_val."""
    if min_val > max_val:
        raise ValueError("min_val must be <= max_val")
    return max(min_val, min(value, max_val))


def factorial(n: int) -> int:
    """Calculate the factorial of a non-negative integer."""
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def gcd(a: int, b: int) -> int:
    """Calculate the greatest common divisor of two integers."""
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Both arguments must be integers")
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """Calculate the least common multiple of two integers."""
    if a == 0 and b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def is_prime(n: int) -> bool:
    """Check if a number is prime."""
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def fibonacci(n: int) -> List[int]:
    """Generate the first n Fibonacci numbers."""
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return []
    if n == 1:
        return [0]
    seq = [0, 1]
    for _ in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq


def moving_average(numbers: List[float], window: int) -> List[Optional[float]]:
    """Calculate the moving average with the given window size.

    Returns a list of the same length as the input. The first (window - 1)
    entries are None because there aren't enough preceding values.
    """
    if window < 1:
        raise ValueError("Window size must be at least 1")
    if window > len(numbers):
        raise ValueError("Window size cannot exceed list length")
    result: List[Optional[float]] = [None] * (window - 1)
    for i in range(window - 1, len(numbers)):
        window_slice = numbers[i - window + 1 : i + 1]
        result.append(sum(window_slice) / window)
    return result
