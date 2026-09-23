def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
    for i in list2:
        list1.append(i)
    return (sorted(list1))
