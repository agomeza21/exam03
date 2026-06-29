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
