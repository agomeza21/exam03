def cryptic_sorter(strings: list[str]) -> list[str]:

    def count_vowels(s: str) -> int:
        count = 0
        for char in s.lower():
            if char in "aeiou":
                count = count + 1
        return count

    def sort_key(s: str):
        lenght = len(s)
        lowercase = s.lower()
        vowels = count_vowels(s)
        return (lenght, lowercase, vowels)

    result = strings[:]
    for i in range(len(result)):
        for j in range(len(result) - 1 - i):
            left = result[j]
            right = result[j + 1]
            if sort_key(left) > sort_key(right):
                tmp = left
                result[j] = right
                result[j + 1] = tmp

    return result


if __name__ == "__main__":
    p1 = ["banana", "apple", "fig", "kiwi"]
    print("Prueba 1 (Longitud):")
    print("  Entrada:", p1)
    print("  Salida: ", cryptic_sorter(p1))
    print("  Esperado: ['fig', 'kiwi', 'apple', 'banana']\n")

    p2 = ["Cat", "bat", "art"]
    print("Prueba 2 (Orden alfabético/ASCII sin mayúsculas):")
    print("  Entrada:", p2)
    print("  Salida: ", cryptic_sorter(p2))
    print("  Esperado: ['art', 'bat', 'Cat']\n")

    p3 = ["bbb", "bba"]
    print("Prueba 3 (Misma longitud, orden por vocales):")
    print("  Entrada:", p3)
    print("  Salida: ", cryptic_sorter(p3))
    print("  Esperado: ['bba', 'bbb']\n")

    p4 = ["cat", "CAT", "Cat"]
    print("Prueba 4 (Mantiene el orden original si empatan en todo):")
    print("  Entrada:", p4)
    print("  Salida: ", cryptic_sorter(p4))
    print("  Esperado: ['cat', 'CAT', 'Cat']\n")
