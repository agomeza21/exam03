def inter(s1: str, s2: str) -> str:
    result = ""
    for char in s1:
        if char in s2 and char not in result:
            result = result + char
    return result


if __name__ == "__main__":
    # Prueba 1: 'i' no está en la segunda cadena
    print("Prueba 1 ('padinton', 'paqefwtdjnp'):")
    print("  Salida:  ", repr(inter("padinton", "paqefwtdjnp")))
    print("  Esperado: 'padnt'\n")

    # Prueba 2: Caracteres repetidos en s1
    print("Prueba 2 ('ddbbaa', 'abcd'):")
    print("  Salida:  ", repr(inter("ddbbaa", "abcd")))
    print("  Esperado: 'dba'\n")

    # Prueba 3: Sin coincidencias
    print("Prueba 3 ('abc', 'xyz'):")
    print("  Salida:  ", repr(inter("abc", "xyz")))
    print("  Esperado: ''\n")

    # Prueba 4: Sensible a mayúsculas ('H' no está en s2)
    print("Prueba 4 ('Hello', 'hello'):")
    print("  Salida:  ", repr(inter("Hello", "hello")))
    print("  Esperado: 'elo'\n")
