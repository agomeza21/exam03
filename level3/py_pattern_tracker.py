def pattern_tracker(text: str) -> int:
    count = 0
    for i in range(len(text) - 1):
        a = text[i]
        b = text[i + 1]
        if a.isdigit() and b.isdigit():
            a = int(a)
            b = int(b)
            if b == a + 1:
                count = count + 1
    return count


if __name__ == "__main__":
    # Prueba 1: Pares válidos sencillos (12 y 23) -> 2 parejas
    print("Prueba 1 ('123'):  ",
          pattern_tracker("123"))  # Debe dar 2 (1->2 y 2->3)

    # Prueba 2: Con letras intercaladas
    print("Prueba 2 ('a12b34c56'):  ",
          pattern_tracker("a12b34c56"))  # Debe dar 3 (1->2, 3->4, 5->6)

    # Prueba 3: El caso de 9 seguido de 0 (NO válido)
    print("Prueba 3 ('8901'):  ",
          pattern_tracker("8901"))  # Debe dar 2 (8->9 y 0->1, 9->0 NO)

    # Prueba 4: Dígitos descendentes o iguales
    print("Prueba 4 ('3211'):  ", pattern_tracker("3211"))  # Debe dar 0

    # Prueba 5: Sin dígitos o texto muy corto
    print("Prueba 5 ('a'):  ", pattern_tracker("a"))  # Debe dar 0
