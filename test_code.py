import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([3, 2, 1], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 1, 3, 2], [1, 2, 3, 3]),
        (["pear", "apple", "orange"], ["apple", "orange", "pear"]),
    ],
)
def test_bubble_sort(values, expected):
    original = values.copy()

    result = bubble_sort(values)

    assert result == expected
    assert result is values


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (0, 0),
        (1, 1),
        (3, 14),
        (5, 55),
    ],
)
def test_sum_of_squares(n, expected):
    assert sum_of_squares(n) == expected


def test_bubble_sort_handles_negative_numbers():
    values = [-3, 5, -1, 0]

    assert bubble_sort(values) == [-3, -1, 0, 5]
