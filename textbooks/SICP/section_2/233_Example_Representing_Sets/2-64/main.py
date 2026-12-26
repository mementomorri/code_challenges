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


def list_to_tree(elements):
    tree, _ = partial_tree(elements, len(elements), 0)
    return tree


def partial_tree(elements, n, start):
    if n == 0:
        return None, start

    left_size = (n - 1) // 2
    left_tree, entry_index = partial_tree(elements, left_size, start)

    this_entry = elements[entry_index]
    right_size = n - (left_size + 1)

    right_tree, next_index = partial_tree(
        elements,
        right_size,
        entry_index + 1,
    )

    return make_tree(this_entry, left_tree, right_tree), next_index


if __name__ == "__main__":
    tree_216 = list_to_tree([1, 3, 5, 7, 9, 11])
    print(f'list_to_tree: {tree_216}')
    print(
        f'partial_tree: {partial_tree([7, [3, [1, None, None], [5, None, None]], [11, [9, None, None], None]], 2, 1)}'
    )
    """
    A: The function partial_tree(elts, n) returns 
    a pair whose head is a balanced tree for the 
    first ⌊(n−1)/2⌋ elements of elts, and whose 
    tail is the list containing the remaining elements 
    of elts. It works by calling itself recursively, 
    to construct the left subtree and right subtree, 
    and then makes the tree, and the required return 
    pair. Thus, the overall function list_to_tree just 
    needs to call partial_tree with the given list and 
    its length, and return the head of the result. 
    B: O(n)
    """
