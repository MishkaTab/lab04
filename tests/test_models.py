import pytest

from src.models import Stack


def test_stack() -> None:

    stack = Stack()

    stack.add_item(10)
    stack.add_item("abc")

    assert stack.next_item() == "abc"

    assert len(stack) == 2

    assert bool(stack)

    assert stack.pop_item() == "abc"

    assert stack.pop_item() == 10

    assert len(stack) == 0

    assert not stack


def test_empty_pop() -> None:

    with pytest.raises(IndexError):
        Stack().pop_item()


def test_empty_next() -> None:

    with pytest.raises(IndexError):
        Stack().next_item()
