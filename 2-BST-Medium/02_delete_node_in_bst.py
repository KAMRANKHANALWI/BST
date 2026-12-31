"""
Problem: Delete a Node in BST

Pattern: BST Traversal / Subtree Reconnection

Key Observation:
Deleting a node requires preserving the BST ordering property.

Three cases:
1. Leaf node: Return None.
2. One child: Return the existing child.
3. Two children:
   - Take the left subtree as the replacement.
   - Find its rightmost node.
   - Attach the original right subtree to it.
   - Return the left subtree.

Approach:
1. Search for the target using BST ordering.
2. When the target is found, call helper().
3. Handle the three deletion cases inside helper().
4. Reconnect the parent's child pointer.
5. Return the original root.

Pseudocode:

FUNCTION findLastRight(node):

    WHILE node.right is NOT NULL:
        node = node.right

    RETURN node


FUNCTION helper(root):

    IF root.left is NULL:
        RETURN root.right

    IF root.right is NULL:
        RETURN root.left

    right_child = root.right

    last_right = findLastRight(root.left)

    last_right.right = right_child

    RETURN root.left


FUNCTION deleteNode(root, key):

    IF root is NULL:
        RETURN NULL

    IF root.data == key:
        RETURN helper(root)

    current = root

    WHILE current is NOT NULL:

        IF key < current.data:

            IF current.left is NOT NULL
               AND current.left.data == key:

                current.left = helper(current.left)
                BREAK

            ELSE:
                current = current.left

        ELSE:

            IF current.right is NOT NULL
               AND current.right.data == key:

                current.right = helper(current.right)
                BREAK

            ELSE:
                current = current.right

    RETURN root


Complexity:
Time: O(H) - H is the height of the BST.
Space: O(1) - Iterative traversal uses constant space.

Note:
The two-child case uses the inorder predecessor
to reconnect the left and right subtrees.
"""


class TreeNode:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


def find_last_right(node):

    while node.right is not None:
        node = node.right

    return node


def helper(root):

    # Case 1: No left child.
    # The right child can directly replace this node.
    if root.left is None:
        return root.right

    # Case 2: No right child.
    # The left child can directly replace this node.
    if root.right is None:
        return root.left

    # Case 3: Both children exist.
    # Attach the right subtree to the rightmost
    # node of the left subtree.
    right_child = root.right

    last_right = find_last_right(root.left)

    last_right.right = right_child

    return root.left


def delete_node(root, key):

    if root is None:
        return None

    # Special case: The node to delete is the root.
    if root.data == key:
        return helper(root)

    current = root

    while current is not None:

        if key < current.data:

            # Check whether the left child is the target.
            if current.left is not None and current.left.data == key:

                current.left = helper(current.left)
                break

            else:
                current = current.left

        else:

            # Check whether the right child is the target.
            if current.right is not None and current.right.data == key:

                current.right = helper(current.right)
                break

            else:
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


def build_sample_bst():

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

    return root


if __name__ == "__main__":

    # Test 1: Delete a leaf node.
    root = build_sample_bst()

    print("Before deleting leaf node (2):")
    print(inorder(root))

    root = delete_node(root, 2)

    print("After deletion:")
    print(inorder(root))

    # Test 2: Delete a node with one child.
    root = TreeNode(10)
    root.left = TreeNode(5)
    root.right = TreeNode(15)
    root.left.right = TreeNode(7)

    print("\nBefore deleting one-child node (5):")
    print(inorder(root))

    root = delete_node(root, 5)

    print("After deletion:")
    print(inorder(root))

    # Test 3: Delete a node with two children.
    root = build_sample_bst()

    print("\nBefore deleting two-child node (5):")
    print(inorder(root))

    root = delete_node(root, 5)

    print("After deletion:")
    print(inorder(root))

    # Test 4: Delete the root node.
    root = build_sample_bst()

    print("\nBefore deleting root node (10):")
    print(inorder(root))

    root = delete_node(root, 10)

    print("After deletion:")
    print(inorder(root))

    # Test 5: Delete a value that doesn't exist.
    root = build_sample_bst()

    print("\nBefore deleting missing node (99):")
    print(inorder(root))

    root = delete_node(root, 99)

    print("After deletion:")
    print(inorder(root))
