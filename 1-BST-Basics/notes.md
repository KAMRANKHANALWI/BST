
# 1. BST Basics

Problems covered from Striver A2Z DSA Sheet (L39–L42).

| No. | Problem             | Pattern               | Video |
| --- | ------------------- | --------------------- | ----- |
| 01  | Introduction to BST | BST Ordering Property | L39   |
| 02  | Search in BST       | BST Traversal         | L40   |
| 03  | Ceil in BST         | Candidate Tracking    | L41   |
| 04  | Floor in BST        | Candidate Tracking    | L42   |

---

## 1. Introduction to Binary Search Tree

### 1.1 What is a BST?

A Binary Search Tree is a Binary Tree that follows
a specific ordering property.

$$
\boxed{\color{#1f6feb}{Left < Root < Right}}
$$

- Every value in the left subtree is smaller than the root.
- Every value in the right subtree is greater than the root.
- Both subtrees must independently follow the same rule.

### 1.2 Binary Tree vs BST

**Ordinary Binary Tree:**

```text
          10
         /  \
        20   5
       / \
      3  15
```

No ordering rule is required.

**Binary Search Tree:**

```text
          10
         /  \
        5    15
       / \   / \
      2   7 12  20
```

Every node follows the BST ordering property.

$$
\color{#1f6feb}{Every\ BST\ is\ a\ Binary\ Tree}
$$

But every Binary Tree is not a BST.

### 1.3 Important Observation: Entire Subtree

BST ordering applies to all descendants, not just
the immediate children.

Consider:

```text
          10
         /  \
        5    20
            /
           8
```

This is NOT a valid BST.

Although 8 < 20, it is in the right subtree of 10.

Therefore, it must also satisfy:

$$
\color{#1f6feb}{8 > 10}
$$

Since this condition fails, the tree is invalid.

### 1.4 Inorder Traversal of BST

Inorder traversal:

```text
Left → Root → Right
```

For the BST:

```text
          10
         /  \
        5    15
       / \   / \
      2   7 12  20
```

Output:

```text
[2, 5, 7, 10, 12, 15, 20]
```

**Key Observation:**

$$
\boxed{\color{#1f6feb}{Inorder(BST) = Sorted\ Ascending\ Order}}
$$

This property is useful in:

- Kth Smallest / Largest
- BST Iterator
- Two Sum in BST
- Recover BST

### 1.5 Python Node Representation

Same TreeNode structure used in Binary Trees:

```python
class TreeNode:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None
```

A BST uses the same node structure as a Binary Tree.
The difference is how the values are arranged.

---

## 2. Search in a Binary Search Tree

### 2.1 Problem

Given the root of a BST and a target value,
find the node containing that value.

Return the node if found, otherwise return None.

### 2.2 Key Observation

At every node, compare the target with the current value.

| Condition         | Decision   |
| ----------------- | ---------- |
| Target == Current | Found      |
| Target < Current  | Move Left  |
| Target > Current  | Move Right |

$$
\color{#1f6feb}{BST\ eliminates\ one\ subtree\ at\ every\ step}
$$

### 2.3 Example

Search for 12:

```text
          10
         /  \
        5    15
       / \   / \
      2   7 12  20
```

| Step | Current | Comparison | Movement |
| ---- | ------: | ---------- | -------- |
| 1    |      10 | 12 > 10    | Right    |
| 2    |      15 | 12 < 15    | Left     |
| 3    |      12 | 12 == 12   | Found    |

### 2.4 Pseudocode

```text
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
```

### 2.5 Complexity

Let H be the height of the BST.

| Complexity | Value | Reason                     |
| ---------- | ----- | -------------------------- |
| Time       | O(H)  | At most one node per level |
| Space      | O(1)  | Iterative approach         |

- Balanced BST: O(log N)
- Skewed BST: O(N)

---

## 3. Ceil in a Binary Search Tree

### 3.1 Problem

Given a BST and a key, find the smallest value
greater than or equal to the key.

If no such value exists, return -1.

$$
\boxed{\color{#1f6feb}{Ceil(x) = \min(v \geq x)}}
$$

### 3.2 Key Observation

Maintain a candidate variable.

| Condition      | Action                     |
| -------------- | -------------------------- |
| Key == Current | Return current             |
| Key < Current  | Store candidate, move left |
| Key > Current  | Move right                 |

**Why move left after finding a candidate?**

Because we want the smallest valid value.
The left subtree may contain a smaller valid candidate.

### 3.3 Example

Find Ceil of 11:

```text
          10
         /  \
        5    15  ← candidate = 15
       / \   /
      2   7 12  ← candidate = 12
```

| Step | Current | Comparison | Candidate | Movement |
| ---- | ------: | ---------- | --------: | -------- |
| 1    |      10 | 11 > 10    |        -1 | Right    |
| 2    |      15 | 11 < 15    |        15 | Left     |
| 3    |      12 | 11 < 12    |        12 | Left     |
| 4    |    NULL | End        |        12 | Stop     |

Result:

```text
Ceil = 12
```

### 3.4 Pseudocode

```text
FUNCTION findCeil(root, key):

    ceil = -1
    current = root

    WHILE current is not NULL:

        IF current.data == key:
            RETURN current.data

        ELSE IF key < current.data:
            ceil = current.data
            current = current.left

        ELSE:
            current = current.right

    RETURN ceil
```

### 3.5 Complexity

| Complexity | Value |
| ---------- | ----- |
| Time       | O(H)  |
| Space      | O(1)  |

---

## 4. Floor in a Binary Search Tree

### 4.1 Problem

Given a BST and a key, find the largest value
smaller than or equal to the key.

If no such value exists, return -1.

$$
\boxed{\color{#1f6feb}{Floor(x) = \max(v \leq x)}}
$$

### 4.2 Key Observation

Maintain a candidate variable.

| Condition      | Action                      |
| -------------- | --------------------------- |
| Key == Current | Return current              |
| Key > Current  | Store candidate, move right |
| Key < Current  | Move left                   |

**Why move right after finding a candidate?**

Because we want the largest valid value.
The right subtree may contain a larger value
that is still smaller than or equal to the key.

### 4.3 Example

Find Floor of 18:

```text
          10  ← candidate = 10
            \
             15  ← candidate = 15
               \
                20
               /
             NULL
```

| Step | Current | Comparison | Candidate | Movement |
| ---- | ------: | ---------- | --------: | -------- |
| 1    |      10 | 18 > 10    |        10 | Right    |
| 2    |      15 | 18 > 15    |        15 | Right    |
| 3    |      20 | 18 < 20    |        15 | Left     |
| 4    |    NULL | End        |        15 | Stop     |

Result:

```text
Floor = 15
```

### 4.4 Pseudocode

```text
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
```

### 4.5 Complexity

| Complexity | Value |
| ---------- | ----- |
| Time       | O(H)  |
| Space      | O(1)  |

---

## 5. Ceil vs Floor — Comparison

Consider sorted BST values:

```text
[2, 5, 7, 10, 12, 15, 20]
```

For key = 11:

| Concept | Result | Meaning              |
| ------- | -----: | -------------------- |
| Floor   |     10 | Largest value <= 11  |
| Ceil    |     12 | Smallest value >= 11 |

$$
\boxed{\color{#1f6feb}{Floor \leq Key \leq Ceil}}
$$

### 5.1 Traversal Comparison

| Operation | Candidate condition | Direction |
| --------- | ------------------- | --------- |
| Ceil      | Key < Current       | Left      |
| Floor     | Key > Current       | Right     |

### 5.2 Candidate Tracking Pattern

**Ceil:**

```python
if key < current.data:
    ceil = current.data
    current = current.left
else:
    current = current.right
```

**Floor:**

```python
if key > current.data:
    floor = current.data
    current = current.right
else:
    current = current.left
```

Exact matches should be checked first in both implementations.

---

## 6. Overall Complexity Summary

Let:

- N = Number of nodes
- H = Height of BST

| Problem                | Time | Auxiliary Space |
| ---------------------- | ---- | --------------- |
| Introduction / Inorder | O(N) | O(H)            |
| Search in BST          | O(H) | O(1)            |
| Ceil in BST            | O(H) | O(1)            |
| Floor in BST           | O(H) | O(1)            |

### Balanced vs Skewed BST

| Structure | Height   | BST Search |
| --------- | -------- | ---------- |
| Balanced  | O(log N) | O(log N)   |
| Skewed    | O(N)     | O(N)       |

---

## 7. Important Takeaways

- BST is a Binary Tree with an ordering property.
- Ordering applies to the entire subtree.
- Inorder traversal of BST produces sorted values.
- BST search eliminates one subtree at each step.
- Ceil finds the smallest value >= key.
- Floor finds the largest value <= key.
- Candidate tracking helps find the best valid answer.
- BST operations are not automatically O(log N); height matters.

---

## 8. References

- [Striver A2Z DSA Sheet](https://takeuforward.org/strivers-a2z-dsa-course/strivers-a2z-dsa-course-sheet-2/)
- [Take U Forward YouTube](https://www.youtube.com/@takeUforward)

Playlist lessons: L39–L42.
