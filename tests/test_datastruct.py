import pytest

from src.datastruct import Stack
from src.errors import StackSyntaxError


def test_empty_errors():
    stack = Stack()
    with pytest.raises(StackSyntaxError):
        stack.pop()
    with pytest.raises(StackSyntaxError):
        stack.next()

def test_lifo_order():
    stack = Stack()
    stack.add(1)
    stack.add(2)
    stack.add(3)
    
    assert stack.pop() == 3
    assert stack.pop() == 2
    assert stack.pop() == 1

def test_len_and_bool():
    stack = Stack()
    assert len(stack) == 0
    assert bool(stack) is False
    
    stack.add(10)
    assert len(stack) == 1
    assert bool(stack) is True