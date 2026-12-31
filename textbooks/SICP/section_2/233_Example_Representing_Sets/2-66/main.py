# agreed tree structure [node_value, left, right]


def lookup(k, tree):
    if tree is None:
        return False

    if tree[0] == k:
        return tree
    if k > tree[0]:
        return lookup(k, tree[2])
    else:
        return lookup(k, tree[1])


if __name__ == "__main__":
    test_tree = [5, [4, [2, None, None], None], [6, None, [9, None, None]]]
    get_me_4 = lookup(4, test_tree)
    print(f"The lookup result of 4, of test tree is: {get_me_4}")
