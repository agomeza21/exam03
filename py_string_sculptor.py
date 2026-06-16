def string_sculptor(text: str) -> str:
    count = 0
    result = ""
    for char in text:
        if char == " ":
            count = 0
            result = result + char
        elif char.isalpha():
            if count % 2 == 0:
                result = result + char.lower()
            else:
                result = result + char.upper()
            count = count + 1
        else:
            result = result + char
                
    return result