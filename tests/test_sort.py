from src.sort import bubble_sort, quick_sort


def test_empty_bbl():
    assert bubble_sort([]) == []

def test_single_bbl():
    assert bubble_sort([42]) == [42]

def test_sorted_bbl():
    assert bubble_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_reversed_bbl():
    assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_duplicates_bbl():
    assert bubble_sort([3, 1, 3, 2, 1, 3]) == [1, 1, 2, 3, 3, 3]

def test_negative_bbl():
    assert bubble_sort([-5, 0, -10, 15, -2]) == [-10, -5, -2, 0, 15]


def test_empty_qk():
    assert quick_sort([]) == []

def test_single_qk():
    assert quick_sort([42]) == [42]

def test_sorted_qk():
    assert quick_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_reversed_qk():
    assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_duplicates_qk():
    assert quick_sort([3, 1, 3, 2, 1, 3]) == [1, 1, 2, 3, 3, 3]

def test_negative_qk():
    assert quick_sort([-5, 0, -10, 15, -2]) == [-10, -5, -2, 0, 15]
