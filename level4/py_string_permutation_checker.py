def string_permutation_checker(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False

    for char in s1:
        if s1.count(char) != s2.count(char):
            return False

    return True


if __name__ == "__main__":
    # Prueba 1: Permutaciones válidas
    print("Prueba 1 ('abc', 'bca'):         ",
          string_permutation_checker("abc", "bca"))  # Debe dar True

    # Prueba 2: Cadenas vacías
    print("Prueba 2 ('', ''):               ",
          string_permutation_checker("", ""))  # Debe dar True

    # Prueba 3: Distintas mayúsculas ('A' vs 'a')
    print("Prueba 3 ('abc', 'Abc'):         ",
          string_permutation_checker("abc", "Abc"))  # Debe dar False

    # Prueba 4: Con espacios y signos
    print("Prueba 4 ('a b!', '!b a'):       ",
          string_permutation_checker("a b!", "!b a"))  # Debe dar True

    # Prueba 5: Mismas letras pero diferente frecuencia
    print("Prueba 5 ('aab', 'abb'):         ",
          string_permutation_checker("aab", "abb"))  # Debe dar False
