from .errors import InvalidInputTypeError


def selection_sort(items):
    """Сортировка выбором. Возвращает новый список."""
    try:
        arr = list(items)
        n = len(arr)
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if arr[j] < arr[min_idx]:
                    min_idx = j
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    except TypeError as e:
        raise InvalidInputTypeError("ожидалась итерируемая коллекция сравнимых элементов") from e
    return arr


def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heap_sort(items):
    """Пирамидальная сортировка. Возвращает новый список."""
    try:
        arr = list(items)
        n = len(arr)
        for i in range(n // 2 - 1, -1, -1):
            heapify(arr, n, i)

        for i in range(n - 1, 0, -1):
            arr[i], arr[0] = arr[0], arr[i]
            heapify(arr, i, 0)
    except TypeError as e:
        raise InvalidInputTypeError("ожидалась итерируемая коллекция сравнимых элементов") from e
    return arr
