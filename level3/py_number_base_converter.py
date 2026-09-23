def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    if from_base < 2 or from_base > 36:
        return "ERROR"
    if to_base < 2 or to_base > 36:
        return "ERROR"

    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    number = number.upper()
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


if __name__ == "__main__":
    # Prueba 1: Binario a Hexadecimal (10102 -> A16)
    print("Prueba 1 ('1010', 2, 16):    ",
          number_base_converter("1010", 2, 16))      # Debe dar "A"

    # Prueba 2: Hexadecimal a Decimal (FF16 -> 25510)
    print("Prueba 2 ('FF', 16, 10):      ",
          number_base_converter("FF", 16, 10))        # Debe dar "255"

    # Prueba 3: Soporta minúsculas en la entrada ('ff' -> '255')
    print("Prueba 3 ('ff', 16, 10):      ",
          number_base_converter("ff", 16, 10))        # Debe dar "255"

    # Prueba 4: Dígito inválido para la base de origen (2 en binario)
    print("Prueba 4 ('1020', 2, 10):    ",
          number_base_converter("1020", 2, 10))      # Debe dar "ERROR"

    # Prueba 5: Base fuera del rango 2-36
    print("Prueba 5 ('10', 1, 10):      ",
          number_base_converter("10", 1, 10))        # Debe dar "ERROR"

    # Prueba 6: Conversión del número cero
    print("Prueba 6 ('0', 10, 2):        ",
          number_base_converter("0", 10, 2))         # Debe dar "0"
