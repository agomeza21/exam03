def string_permutation_checker(s1: str, s2: str) -> bool:
    if sorted(s1) == sorted(s2):
        return True
    else:
        return False
