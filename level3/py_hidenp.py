def hidenp(small: str, big: str) -> bool:
    i = 0
    small_len = len(small)
    for j in big:
        if i < small_len:
            if j == small[i]:
                i = i + 1
    result = (i == small_len)
    return result


if __name__ == "__main__":
    # Prueba 1: Coincidencia estándar no consecutiva
    print("Prueba 1 ('abc', 'btacode'):   ", hidenp("abc", "btacode"))  # False
    print("Prueba 2 ('abc', 'a1b2c3'):    ", hidenp("abc", "a1b2c3"))  # True

    # Prueba 3: Sensible a mayúsculas
    print("Prueba 3 ('abc', 'A1B2C3'):    ", hidenp("abc", "A1B2C3"))  # False

    # Prueba 4: Cadena idéntica completa
    print("Prueba 4 ('hello', 'hello'):   ", hidenp("hello", "hello"))  # True

    # Prueba 5: Cadena 'small' vacía
    print("Prueba 5 ('', 'cualquiera'):   ", hidenp("", "cualquiera"))  # True

    # Prueba 6: Faltan caracteres o están desordenados
    print("Prueba 6 ('fgd', 'config'):    ", hidenp("fgd", "config"))  # False
