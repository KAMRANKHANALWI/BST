"""
Problem: Floor in a Binary Search Tree

Pattern: BST Traversal / Candidate Tracking

Key Observation:
Floor is the largest value smaller than or equal to
the given key.

- If key == current.data, we found the exact answer.
- If key > current.data, current can be a candidate.
  Move right to find a potentially larger candidate.
- If key < current.data, move left because the
  current node and its right subtree are too large.

Approach:
1. Initialize floor = -1.
2. Start traversal from the root.
3. If an exact match is found, return it.
4. If current.data < key, update floor and move right.
5. Otherwise, move left.
6. Return the stored candidate after traversal.

Pseudocode:

FUNCTION findFloor(root, key):

    floor = -1
    current = root

    WHILE current is not NULL:

        IF current.data == key:
            RETURN current.data

        ELSE IF key > current.data:
            floor = current.data
            current = current.right

        ELSE:
            current = current.left

    RETURN floor

Complexity:
Time: O(H) - H is the height of the BST.
Space: O(1) - Iterative approach uses constant space.
"""


class TreeNode:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


def find_floor(root, key):

    floor = -1
    current = root

    while current is not None:

        if current.data == key:
            return current.data

        elif key > current.data:
            floor = current.data
            current = current.right

        else:
            current = current.left

    return floor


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

    # Test 1: Key exists between two nodes
    key = 11
    print(f"Floor of {key}: {find_floor(root, key)}")

    # Test 2: Exact match
    key = 7
    print(f"Floor of {key}: {find_floor(root, key)}")

    # Test 3: Key greater than maximum BST value
    key = 25
    print(f"Floor of {key}: {find_floor(root, key)}")

    # Test 4: Key smaller than minimum BST value
    key = 1
    print(f"Floor of {key}: {find_floor(root, key)}")
