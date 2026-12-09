import pytest

from src.recurr import iter_quick_pow, recursive_iter_quick_pow


def test_quick_pow() -> None:

    for quick_pow in (iter_quick_pow, recursive_iter_quick_pow):
        assert quick_pow(2, 0) == 1
        assert quick_pow(-2, 3) == -8
        assert quick_pow(2, 6) == 64
        assert quick_pow(2, -2) == 0.25


def test_invalid_degree() -> None:

    with pytest.raises(ValueError):
        recursive_iter_quick_pow(2, 3.3)


def test_invalid_base() -> None:

    with pytest.raises(ValueError):
        recursive_iter_quick_pow("abc", 0)
