def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    result = []
    for row in matrix:
        result.append(row[::-1])
    return result


if __name__ == "__main__":
    # Prueba 1: Matriz estándar de 3x3
    m1 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    print("Prueba 1 (Matriz 3x3):")
    print("  Entrada:", m1)
    print("  Salida: ", mirror_matrix(m1))
    print("  Esperado: [[3, 2, 1], [6, 5, 4], [9, 8, 7]]\n")

    # Prueba 2: Matriz rectangular de 2x4
    m2 = [
        [1, 0, 0, 1],
        [1, 2, 3, 4]
    ]
    print("Prueba 2 (Matriz 2x4):")
    print("  Entrada:", m2)
    print("  Salida: ", mirror_matrix(m2))
    print("  Esperado: [[1, 0, 0, 1], [4, 3, 2, 1]]\n")

    # Prueba 3: Matriz vacía
    m3 = []
    print("Prueba 3 (Matriz vacía):")
    print("  Entrada:", m3)
    print("  Salida: ", mirror_matrix(m3))
    print("  Esperado: []\n")
