
"""
Problem: Search in a Binary Search Tree

Pattern: BST Traversal / Iterative Search

Key Observation:
At every node:
- If target < current node, move left.
- If target > current node, move right.
- If equal, return the current node.

BST ordering allows us to eliminate one subtree
at every step.

Approach:
1. Start from the root.
2. Compare the target with the current node.
3. Move left or right based on BST ordering.
4. Return the node if found.
5. Return None if the search reaches an empty node.

Pseudocode:

FUNCTION searchBST(root, val):

    current = root

    WHILE current is not NULL:

        IF current.data == val:
            RETURN current

        ELSE IF val < current.data:
            current = current.left

        ELSE:
            current = current.right

    RETURN NULL

Complexity:
Time: O(H) - H is the height of the BST.
Space: O(1) - Iterative approach uses constant space.
"""


class TreeNode:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


def search_bst(root, val):

    current = root

    while current is not None:

        if current.data == val:
            return current

        elif val < current.data:
            current = current.left

        else:
            current = current.right

    return None


if __name__ == "__main__":

    # Construct BST:
    #
    #             10
    #            /  \
    #           5    15
    #          / \   / \
    #         2   7 12  20

    root = TreeNode(10)

    root.left = TreeNode(5)
    root.right = TreeNode(15)

    root.left.left = TreeNode(2)
    root.left.right = TreeNode(7)

    root.right.left = TreeNode(12)
    root.right.right = TreeNode(20)

    # Test 1: Target exists
    target = 12

    result = search_bst(root, target)

    if result is not None:
        print(f"Target {target} found: {result.data}")
    else:
        print(f"Target {target} not found.")

    # Test 2: Target doesn't exist
    target = 18

    result = search_bst(root, target)

    if result is not None:
        print(f"Target {target} found: {result.data}")
    else:
        print(f"Target {target} not found.")
