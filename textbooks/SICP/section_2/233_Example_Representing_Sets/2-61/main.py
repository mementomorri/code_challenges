def is_element_of_set(x, s):
    if not s:
        return False
    if x == s[0]:
        return True
    if x < s[0]:
        return False
    return is_element_of_set(x, s[1:])


def adjoin_set(x, s):
    if not s:
        return [x]
    if x < s[0]:
        return [x] + s
    if x == s[0]:
        return s
    else:
        return [s[0]] + adjoin_set(x, s[1:])


def intersection_set(s1, s2):
    if not s1 or not s2:
        return []
    else:
        x1 = s1[0]
        x2 = s2[0]
        if s1[0] == s2[0]:
            return [x1] + intersection_set(s1[1:], s2[1:])
        if x1 < x2:
            return intersection_set(s1[1:], s2)
        return intersection_set(s1, s2[1:])


def union_set(s1, s2):
    if not s1:
        return s2
    if not s2:
        return s1

    if is_element_of_set(s1[0], s2):
        return union_set(s1[1:], s2)
    return [s1[0]] + union_set(s1[1:], s2)


if __name__ == "__main__":
    print(is_element_of_set(1, [1, 2, 3]))
    print(adjoin_set(4, [1, 2, 3]))
    print(intersection_set([1, 2, 3], [2, 3, 5]))
    # print(union_set([1, 2, 3, 4], [2, 3, 4, 5]))
