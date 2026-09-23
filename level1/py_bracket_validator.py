def bracket_validator(s: str) -> bool:
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for char in s:
        if char in '([{':
            stack.append(char)
        elif char in ')]}':
            if not stack or stack.pop() != pairs[char]:
                return False
    return len(stack) == 0


if __name__ == "__main__":
    print("Prueba 1 '(){}[]':", bracket_validator("(){}[]"))  # Debe dar True
    print("Prueba 2 '({[]})':", bracket_validator("({[]})"))  # Debe dar True
    print("Prueba 3 '(]':    ", bracket_validator("(]"))      # Debe dar False
    print("Prueba 4 '([)]':  ", bracket_validator("([)]"))    # Debe dar False
    print("Prueba 5 ']':     ", bracket_validator("]"))       # Debe dar False
