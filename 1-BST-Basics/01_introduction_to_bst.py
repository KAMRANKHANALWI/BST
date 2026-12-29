"""
Problem: Introduction to Binary Search Tree

Pattern: BST Ordering Property

Key Observation:
A BST follows the ordering rule:
All values in the left subtree < Root < All values
in the right subtree.

Inorder traversal of a BST produces sorted values.

Approach:
1. Create a TreeNode class.
2. Construct a sample BST manually.
3. Perform inorder traversal.
4. Observe that the resulting values are sorted.

Complexity:
Time: O(N) - Every node is visited once.
Space: O(N) - Result list and recursion stack.
"""


class TreeNode:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


def inorder(root):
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

    # Construct a Binary Search Tree manually.
    #
    #             10
    #            /  \
    #           5    15
    #          / \
    #         2   7

    root = TreeNode(10)

    root.left = TreeNode(5)
    root.right = TreeNode(15)

    root.left.left = TreeNode(2)
    root.left.right = TreeNode(7)

    print("Binary Search Tree:")
    print("        10")
    print("       /  \\")
    print("      5    15")
    print("     / \\")
    print("    2   7")

    print("\nInorder Traversal:")
    print(inorder(root))
