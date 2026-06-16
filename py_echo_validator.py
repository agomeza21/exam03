def echo_validator(text: str) -> bool:
    string = text.lower().replace(" ", "")
    if string == "":
        return False
    if string == string[::-1]:
        return True
    return False