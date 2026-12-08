import pytest

from src.errors import RecursiveInputError
from src.recur import fast_power, fast_power_iter, fibonacci, fibonacci_iter


def test_fibonacci():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(10) == 55

def test_fibonacci_error():
    with pytest.raises(RecursiveInputError):
        fibonacci(-1)

def test_fast_power():
    assert fast_power(2, 0) == 1
    assert fast_power(2, 3) == 8
    assert fast_power(2, 10) == 1024
    assert fast_power(2, -2) == 0.25

def test_fibonacci_iter():
    assert fibonacci_iter(0) == 0
    assert fibonacci_iter(1) == 1
    assert fibonacci_iter(10) == 55
    assert fibonacci_iter(20) == 6765

def test_fibonacci_iter_error():
    with pytest.raises(RecursiveInputError):
        fibonacci_iter(-1)

def test_fast_power_iter():
    assert fast_power_iter(2, 0) == 1
    assert fast_power_iter(2, 3) == 8
    assert fast_power_iter(2, 10) == 1024
    assert fast_power_iter(3, 4) == 81

def test_fast_power_iter_negative():
    assert fast_power_iter(2, -2) == 0.25