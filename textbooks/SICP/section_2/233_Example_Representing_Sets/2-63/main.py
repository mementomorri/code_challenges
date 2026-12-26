def entry(tree):
    return tree[0]


def left_branch(tree):
    return tree[1]


def right_branch(tree):
    return tree[2]


def make_tree(value, left, right):
    return [value, left, right]


def is_element_of_set(x, tree):
    if tree is None:
        return False
    if x == entry(tree):
        return True
    if x < entry(tree):
        return is_element_of_set(x, left_branch(tree))
    return is_element_of_set(x, right_branch(tree))


def adjoin_set(x, tree):
    if tree is None:
        return make_tree(x, None, None)
    if x == entry(tree):
        return tree
    if x < entry(tree):
        return make_tree(
            entry(tree),
            adjoin_set(x, left_branch(tree)),
            right_branch(tree),
        )
    return make_tree(
        entry(tree),
        left_branch(tree),
        adjoin_set(x, right_branch(tree)),
    )


def tree_to_list_1(tree):
    if tree is None:
        return []
    return tree_to_list_1(left_branch(tree)) + [entry(tree)] + tree_to_list_1(right_branch(tree))


def tree_to_list_2(tree):
    result = []

    def traverse(node):
        if node is None:
            return
        traverse(left_branch(node))
        result.append(entry(node))
        traverse(right_branch(node))

    traverse(tree)
    return result


def sorted_list_to_tree(values):
    if not values:
        return None

    middle = len(values) // 2
    return make_tree(
        values[middle],
        sorted_list_to_tree(values[:middle]),
        sorted_list_to_tree(values[middle + 1 :]),
    )


if __name__ == "__main__":
    tree_216 = sorted_list_to_tree([1, 3, 5, 7, 9, 11])
    tree_216_to_list_1 = tree_to_list_1(tree_216)
    print(f"tree_to_list_1: {tree_216_to_list_1}")
    tree_216_to_list_2 = tree_to_list_2(tree_216)
    print(f"tree_to_list_2: {tree_216_to_list_2}")
    # A: Looks like they produce the same result
    # B: They are different in order of growth
    # tree_to_list_1 grows faster due to
    # how it copies elements, concatination is
    # slower, it recopies elements over and over.
    # Whereas tree_to_list_2 performs appending
    # in constant time, all the time, just by appending
    # items to the end.
