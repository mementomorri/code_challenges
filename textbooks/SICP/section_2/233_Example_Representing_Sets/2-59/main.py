def is_element_of_set(x, s):
    if not s:
        return False
    if x == s[0]:
        return True
    return is_element_of_set(x, s[1:])


def adjoin_set(x, s):
    if is_element_of_set(x, s):
        return s
    else:
        return s + [x]


def intersection_set(s1, s2):
    if not s1 or not s2:
        return []
    if is_element_of_set(s1[0], s2):
        return [s1[0]] + intersection_set(s1[1:], s2)
    return intersection_set(s1[1:], s2)


def union_set(s1, s2):
    if not s1:
        return s2
    if not s2:
        return s1

    if is_element_of_set(s1[0], s2):
        return union_set(s1[1:], s2)
    return [s1[0]] + union_set(s1[1:], s2)


if __name__ == "__main__":
    print(is_element_of_set(1, [2, 1, 3]))
    print(adjoin_set(4, [2, 1, 3]))
    print(intersection_set([1, 2, 3], [4, 2, 5]))
    print(union_set([1, 2, 3, 4], [2, 3, 4, 5]))
