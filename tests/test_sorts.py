from src.sorts import merge_sort, selection_sort


def test_empty_array() -> None:

    assert merge_sort([]) == []
    assert selection_sort([]) == []


def test_one_element() -> None:

    assert merge_sort([5]) == [5]
    assert selection_sort([5]) == [5]


def test_sorted_array() -> None:

    assert merge_sort([1, 2, 3]) == [1, 2, 3]
    assert selection_sort([1, 2, 3]) == [1, 2, 3]


def test_reverse_array() -> None:

    assert merge_sort([3, 2, 1]) == [1, 2, 3]
    assert selection_sort([3, 2, 1]) == [1, 2, 3]


def test_duplicates_and_negative_numbers() -> None:

    array = [2, -1, 2, -3]
    assert merge_sort(array) == [-3, -1, 2, 2]
    assert array == [2, -1, 2, -3]
    assert selection_sort(array) == [-3, -1, 2, 2]
    assert array == [2, -1, 2, -3]
