import pytest

from src.errors import GenerationError
from src.generator import lotofdpcgen, quitesortgen, randgen, reversegen, sortedgen


def test_reproducibility():
    assert randgen(10, seed=42) == randgen(10, seed=42)

def test_different_seeds():
    assert randgen(10, seed=42) != randgen(10, seed=43)

def test_sizes():
    assert len(randgen(100, seed=1)) == 100
    assert len(sortedgen(100, seed=1)) == 100
    assert len(reversegen(100, seed=1)) == 100
    assert len(quitesortgen(100, seed=1)) == 100
    assert len(lotofdpcgen(100, seed=1)) == 100

def test_sorted_gen():
    arr = sortedgen(10, seed=42)
    assert arr == sorted(arr)

def test_reversed_gen():
    arr = reversegen(10, seed=42)
    assert arr == sorted(arr, reverse=True)

def test_size_error():
    with pytest.raises(GenerationError):
        randgen(-5, seed=42)

def test_left_error():
    with pytest.raises(GenerationError):
        quitesortgen(10, left=0, seed=42)

def test_unique_error():
    with pytest.raises(GenerationError):
        lotofdpcgen(10, unique=0, seed=42)