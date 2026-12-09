from types import GeneratorType

from src.generators import (
    almost_sorted_array,
    duplicates_array,
    random_array,
    reverse_array,
    sorted_array,
)


def test_random_array_seed() -> None:

    first = list(random_array(20, 42))
    second = list(random_array(20, 42))

    assert first == second
    assert len(first) == 20


def test_sorted_array_seed() -> None:

    first = list(sorted_array(20, 42))
    second = list(sorted_array(20, 42))

    assert first == second
    assert len(first) == 20


def test_reverse_array_seed() -> None:

    first = list(reverse_array(20, 42))
    second = list(reverse_array(20, 42))

    assert first == second
    assert len(first) == 20


def test_almost_sorted_array_seed() -> None:

    first = list(almost_sorted_array(20, 42))
    second = list(almost_sorted_array(20, 42))

    assert first == second
    assert len(first) == 20


def test_duplicates_array_seed() -> None:

    first = list(duplicates_array(20, 42))
    second = list(duplicates_array(20, 42))

    assert first == second
    assert len(first) == 20


def test_generator_types() -> None:

    assert isinstance(random_array(20, 42), GeneratorType)
    assert isinstance(sorted_array(20, 42), GeneratorType)
    assert isinstance(reverse_array(20, 42), GeneratorType)
    assert isinstance(almost_sorted_array(20, 42), GeneratorType)
    assert isinstance(duplicates_array(20, 42), GeneratorType)
