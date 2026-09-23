def twist_sequence(arr: list[int], k: int) -> list[int]:
    result = []
    if len(arr) == 0:
        return []
    k = k % len(arr)
    while k > 0:
        result.insert(0, arr[-1])
        arr.pop()
        k = k - 1
    for i in arr:
        result.append(i)
    return result
