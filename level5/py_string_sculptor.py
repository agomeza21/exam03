def string_sculptor(text: str) -> str:
    count = 0
    result = ""
    for char in text:
        if char == " ":
            count = 0
            result = result + char
        elif char.isalpha():
            if count % 2 == 0:
                result = result + char.lower()
            else:
                result = result + char.upper()
            count = count + 1
        else:
            result = result + char

    return result


if __name__ == "__main__":
    # Prueba 1: Texto básico alternado
    print("Prueba 1 ('HELLO WORLD'):  ",
          repr(string_sculptor("HELLO WORLD")))
    # Esperado: 'hElLo wOrLd'
    # (notar que tras el espacio la 'w' vuelve a minúscula)

    # Prueba 2: Con símbolos y números (no deben alterar la cuenta)
    print("Prueba 2 ('a1b2c3'):        ", repr(string_sculptor("a1b2c3")))
    # Esperado: 'a1B2c3'
    # ('a' minúscula, '1' ignora, 'b' mayúscula, '2' ignora, 'c' minúscula)

    # Prueba 3: Varios espacios seguidos
    print("Prueba 3 ('PYTHON   CODE'): ",
          repr(string_sculptor("PYTHON   CODE")))
    # Esperado: 'pYtHoN   cOdE'

    # Prueba 4: Cadena vacía
    print("Prueba 4 (''):              ", repr(string_sculptor("")))
    # Esperado: ''
