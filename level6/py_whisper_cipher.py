def whisper_cipher(text: str, shift: int) -> str:
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            position = ord(char) - base
            shifted = position + shift
            wrapped = shifted % 26
            new_char = chr(wrapped + base)
            result += new_char
        else:
            result += char
    return result


if __name__ == "__main__":
    # Prueba 1: Desplazamiento positivo estándar (shift=3)
    print("Prueba 1 ('abc XYZ', 3):  ", repr(whisper_cipher("abc XYZ", 3)))
    # Esperado: 'def ABC'

    # Prueba 2: Desplazamiento negativo (shift=-1)
    print("Prueba 2 ('bcd ABC', -1): ", repr(whisper_cipher("bcd ABC", -1)))
    # Esperado: 'abc ZAB'

    # Prueba 3: Con símbolos, espacios y números
    print("Prueba 3 ('Hello, World! 123', 5):",
          repr(whisper_cipher("Hello, World! 123", 5)))
    # Esperado: 'Mjqqt, Btwqi! 123'

    # Prueba 4: Desplazamiento mayor a 26 (shift=28 equivale a shift=2)
    print("Prueba 4 ('abc', 28):     ", repr(whisper_cipher("abc", 28)))
    # Esperado: 'cde'
