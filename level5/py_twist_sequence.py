def twist_sequence(arr: list[int], k: int) -> list[int]:
    if len(arr) == 0:
        return []

    k = k % len(arr)
    result = []

    start_index = len(arr) - k

    for i in range(start_index, len(arr)):
        result.append(arr[i])

    for i in range(0, start_index):
        result.append(arr[i])

    return result


if __name__ == "__main__":
    # Prueba 1: Rotar 2 posiciones a la derecha
    print("Prueba 1 ([1, 2, 3, 4, 5], k=2):",
          twist_sequence([1, 2, 3, 4, 5], 2))
    # Esperado: [4, 5, 1, 2, 3]

    # Prueba 2: k mayor que la longitud del array
    # (k=7 en array de 5 -> equivale a k=2)
    print("Prueba 2 ([1, 2, 3, 4, 5], k=7):",
          twist_sequence([1, 2, 3, 4, 5], 7))
    # Esperado: [4, 5, 1, 2, 3]

    # Prueba 3: k=0 (sin cambios)
    print("Prueba 3 ([1, 2, 3], k=0):      ", twist_sequence([1, 2, 3], 0))
    # Esperado: [1, 2, 3]

    # Prueba 4: Array vacío
    print("Prueba 4 ([], k=3):             ", twist_sequence([], 3))
    # Esperado: []
