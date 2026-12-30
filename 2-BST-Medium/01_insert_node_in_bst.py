"""
Problem: Insert a Given Node in BST

Pattern: BST Traversal / Iterative Insertion

Key Observation:
A new node must be inserted at the first available
NULL position that satisfies the BST ordering property.

- If val < current.data, move left.
- If val > current.data, move right.
- When the required child is NULL, insert the new node.

Approach:
1. Create a new node containing the given value.
2. If the BST is empty, return the new node as root.
3. Start traversal from the root.
4. Compare the new value with the current node.
5. Move left or right based on BST ordering.
6. When the required child is NULL, attach the new node.
7. Return the original root.

Pseudocode:

FUNCTION insertIntoBST(root, val):

    newNode = CREATE TreeNode(val)

    IF root is NULL:
        RETURN newNode

    current = root

    WHILE TRUE:

        IF val < current.data:

            IF current.left is NULL:
                current.left = newNode
                BREAK

            current = current.left

        ELSE:

            IF current.right is NULL:
                current.right = newNode
                BREAK

            current = current.right

    RETURN root

Complexity:
Time: O(H) - H is the height of the BST.
Space: O(1) - Iterative approach uses constant space.

Assumption:
The BST contains unique values. The inserted value
is not already present.
"""


class TreeNode:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


def insert_into_bst(root, val):

    new_node = TreeNode(val)

    # If BST is empty, the new node becomes the root.
    if root is None:
        return new_node

    current = root

    while True:

        if val < current.data:

            # Found the correct empty position on the left.
            if current.left is None:
                current.left = new_node
                break

            current = current.left

        else:

            # Found the correct empty position on the right.
            if current.right is None:
                current.right = new_node
                break

            current = current.right

    return root


def inorder(root):
    """Return BST values in sorted ascending order."""

    result = []

    def traverse(node):
        if node is None:
            return

        traverse(node.left)
        result.append(node.data)
        traverse(node.right)

    traverse(root)
    return result


if __name__ == "__main__":

    # Construct initial BST:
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

    print("Before insertion:")
    print(inorder(root))

    # Insert a new value.
    val = 8
    root = insert_into_bst(root, val)

    print(f"\nAfter inserting {val}:")
    print(inorder(root))

    # Test insertion into an empty BST.
    empty_root = None
    empty_root = insert_into_bst(empty_root, 25)

    print("\nAfter inserting into an empty BST:")
    print(inorder(empty_root))
