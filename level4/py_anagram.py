def anagram(s1: str, s2: str) -> bool:
    clean_s1 = s1.lower().replace(" ", "")
    clean_s2 = s2.lower().replace(" ", "")

    if len(clean_s1) != len(clean_s2):
        return False

    for char in clean_s1:
        if clean_s1.count(char) != clean_s2.count(char):
            return False

    return True


if __name__ == "__main__":
    # Prueba 1: Anagrama básico con espacios y mayúsculas
    print("Prueba 1 ('Listen', 'Silent'):",
          anagram("Listen", "Silent"))  # Debe dar True

    # Prueba 2: Frase con espacios
    print("Prueba 2 ('rail safety', 'fairy tales'):",
          anagram("rail safety", "fairy tales"))  # True

    # Prueba 3: Mismas letras pero diferente cantidad
    print("Prueba 3 ('hello', 'helloo'):",
          anagram("hello", "helloo"))  # Debe dar False

    # Prueba 4: Distintas letras
    print("Prueba 4 ('rat', 'car'):",
          anagram("rat", "car"))  # Debe dar False
