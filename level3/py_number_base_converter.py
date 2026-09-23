def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    if from_base < 2 or from_base > 36:
        return "ERROR"
    if to_base < 2 or to_base > 36:
        return "ERROR"

    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    value = 0

    for char in number:
        digit = -1
        for i in range(len(digits)):
            if digits[i] == char:
                digit = i
                break
        if digit == -1 or digit >= from_base:
            return "ERROR"
        value = value * from_base + digit

    if value == 0:
        return "0"
    result = ""
    while value > 0:
        remainder = value % to_base
        result = digits[remainder] + result
        value = value // to_base

    return result
