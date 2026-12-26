from .errors import InvalidInputTypeError, InvalidInputValueError


def _check_args(base, exp):
    if isinstance(base, bool) or not isinstance(base, (int, float)):
        raise InvalidInputTypeError("основание должно быть числом")
    if isinstance(exp, bool) or not isinstance(exp, int):
        raise InvalidInputTypeError("степень должна быть целым числом")
    if exp < 0:
        raise InvalidInputValueError("степень не может быть отрицательной")


def fast_pow_iter(base, exp):
    _check_args(base, exp)
    res = 1
    while exp > 0:
        if exp % 2 == 1:
            res *= base
        base *= base
        exp //= 2
    return res


def fast_pow_rec(base, exp):
    _check_args(base, exp)
    if exp == 0:
        return 1
    half = fast_pow_rec(base, exp // 2)
    return half * half if exp % 2 == 0 else half * half * base
