# a basic bubble sort function
def bubble_sort(arr):
    """Sort a list in ascending order using bubble sort.

    Args:
        arr (list): The list to sort. Elements must support comparison with ``>``.

    Returns:
        list: The same list object, with its elements sorted in ascending order.

    The list is modified in place. The time complexity is O(n^2) in the
    average and worst cases and O(n) in the best case. The space complexity
    is O(1) because no additional array-sized storage is used.
    """
    n = len(arr)

    for i in range(n):
        swapped = False

        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr

def sum_of_squares(n):
    """Return the sum of the squares of the first n natural numbers.

    Args:
        n (int): The number of natural numbers to include, starting at 1.

    Returns:
        int: The sum of ``1^2 + 2^2 + ... + n^2``.

    Raises:
        TypeError: If ``n`` is not an integer-like value accepted by
            ``range``.
    """
    return sum(i ** 2 for i in range(1, n + 1))
