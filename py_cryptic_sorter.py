def cryptic_sorter(strings: list[str]) -> list[str]:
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
    
    result = sorted(strings, key=sort_key)
    return result