def cryptic_sorter(strings: list[str]):

    def count_vowels(str):
        count = 0
        for char in str.lower():
            if char in "aeiou":
                count = count + 1
        return count

    def sort_key(str):
        lenght = len(str)
        lowercase = str.lower()
        vowels = count_vowels(str)
        return (lenght, lowercase, vowels, str)

    result = strings[:]
    for i in range(len(result)):
        for j in range(len(result) - 1 - i):
            left = result[j]
            right = result[j + 1]
            left_key = sort_key(left)
            right_key = sort_key(right)
            if left_key > right_key:
                tmp = left
                result[j] = right
                result[j + 1] = tmp

    return result
