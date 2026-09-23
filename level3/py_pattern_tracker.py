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
