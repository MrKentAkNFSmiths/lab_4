import random

from .errors import InvalidInputTypeError, InvalidInputValueError


def _check_size(size):
    if isinstance(size, bool) or not isinstance(size, int):
        raise InvalidInputTypeError("размер должен быть целым")
    if size < 0:
        raise InvalidInputValueError("размер не может быть меньше нуля")


def generate_random(size, seed=None, low=-1000, high=1000):
    _check_size(size)
    rng = random.Random(seed)
    return [rng.randint(low, high) for _ in range(size)]


def generate_sorted(size, seed=None):
    _check_size(size)
    return list(range(size))


def generate_reversed(size, seed=None):
    _check_size(size)
    return list(range(size - 1, -1, -1))


def generate_nearly_sorted(size, seed=None, swaps=None):
    _check_size(size)
    data = list(range(size))
    if size < 2:
        return data
    swaps = max(1, size // 20) if swaps is None else swaps
    rng = random.Random(seed)
    for _ in range(swaps):
        i, j = rng.randrange(size), rng.randrange(size)
        data[i], data[j] = data[j], data[i]
    return data


def generate_duplicates(size, seed=None, unique_count=5):
    _check_size(size)
    if isinstance(unique_count, bool) or not isinstance(unique_count, int):
        raise InvalidInputTypeError("unique_count должен быть целым")
    if unique_count <= 0:
        raise InvalidInputValueError("unique_count должен быть больше нуля")
    choices = list(range(-(unique_count // 2), unique_count - unique_count // 2))
    rng = random.Random(seed)
    return [rng.choice(choices) for _ in range(size)]


DATASETS = {
    "random": generate_random,
    "sorted": generate_sorted,
    "reversed": generate_reversed,
    "nearly_sorted": generate_nearly_sorted,
    "duplicates": generate_duplicates,
}
