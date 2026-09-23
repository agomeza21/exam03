def echo_validator(text: str) -> bool:
    string = ""
    for char in text.lower():
        if char.isalpha():
            string = string + char
    if string == "":
        return False
    if string == string[::-1]:
        return True
    return False


if __name__ == "__main__":
    # Prueba 1: Palíndromo simple con espacios y mayúsculas
    print("Prueba 1 ('A man a plan a canal Panama'):",
          echo_validator("A man a plan a canal Panama"))  # Debe dar True

    # Prueba 2: Con signos de puntuación (coma, signos de admiración)
    print("Prueba 2 ('Anita, lava la tina!'):       ",
          echo_validator("Anita, lava la tina!"))        # Debe dar True

    # Prueba 3: Con números intercalados que deben ignorarse
    print("Prueba 3 ('R1a2c3e4c5a6r'):              ",
          echo_validator("R1a2c3e4c5a6r"))              # Debe dar True

    # Prueba 4: Texto que NO es palíndromo
    print("Prueba 4 ('Hola Mundo'):                  ",
          echo_validator("Hola Mundo"))                  # Debe dar False

    # Prueba 5: Solo símbolos/números sin letras
    print("Prueba 5 ('12345!@#$%'):                  ",
          echo_validator("12345!@#$%"))                  # Debe dar False
