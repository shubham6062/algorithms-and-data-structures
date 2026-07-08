# Binary Search Tree (BST)

## Concept

A Binary Search Tree is a tree-based data structure where each node has at most two children (`left` and `right`), and it follows one crucial ordering rule:

> For any given node, **everything in its left subtree is smaller**, and **everything in its right subtree is greater or equal**.

This rule is applied recursively at every single node, which means an in-order traversal of a BST always visits the values in sorted order. It's what makes searching, inserting, and deleting so efficient compared to an unordered tree or a plain list.

**Core operations:**

1. **Insert:** Starting at the root, compare the new value to the current node. Go left if smaller, right if greater or equal. When you reach an empty spot (`None`), that's where the new node is created.
2. **Search:** Same logic as insert — compare the target to the current node, and go left or right accordingly, until you find it or hit a `None` (not found).
3. **Traversals** — three standard ways to visit every node in a BST:
   - **Pre-order** (Node → Left → Right): useful for copying/serializing a tree.
   - **In-order** (Left → Node → Right): visits nodes in **sorted ascending order** — the signature trait of a BST.
   - **Post-order** (Left → Right → Node): useful for safely deleting a tree (children before parent).

**Complexity:**

| Operation | Average Case | Worst Case | Explanation |
|-----------|--------------|------------|-------------|
| Search | O(log n) | O(n) | Average case assumes a roughly balanced tree; worst case happens if the tree degenerates into a straight line (e.g., inserting already-sorted data) |
| Insert | O(log n) | O(n) | Same reasoning as search — insert follows the same path-finding logic |
| Traversal (any) | O(n) | O(n) | Every node must be visited exactly once |

- **Space Complexity:** O(n) to store `n` nodes; O(h) extra space for the recursion call stack during traversal/search, where `h` is the height of the tree.
- **Why "average" vs "worst" matters:** A BST's efficiency depends entirely on how balanced it is. If you insert values in a way that keeps the tree bushy (e.g., inserting a shuffled/random sequence), operations are close to O(log n). If you insert already-sorted values, the tree degenerates into what is effectively a linked list, making every operation O(n). Self-balancing variants like AVL trees or Red-Black trees solve this by automatically rebalancing after inserts/deletes.

## Code

```python
class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def pre_order_traversal(node):
    if node is None:
        return
    print(node.data, end=", ")
    pre_order_traversal(node.left)
    pre_order_traversal(node.right)


def in_order_traversal(node):
    if node is None:
        return
    in_order_traversal(node.left)
    print(node.data, end=", ")
    in_order_traversal(node.right)


def post_order_traversal(node):
    if node is None:
        return
    post_order_traversal(node.left)
    post_order_traversal(node.right)
    print(node.data, end=", ")


def search(node, target):
    if node is None:
        return None
    elif node.data == target:
        return node
    elif target < node.data:
        return search(node.left, target)
    else:
        return search(node.right, target)


def insert(node, data):
    if node is None:
        return TreeNode(data)
    else:
        if data < node.data:
            node.left = insert(node.left, data)
        elif data >= node.data:
            node.right = insert(node.right, data)
    return node
```

**Walkthrough of the code:**
- `TreeNode` is the basic building block — it just holds `data` and pointers to `left`/`right` children (both starting as `None`).
- `search(node, target)` compares `target` to `node.data`. If equal, it found the node. If `target` is smaller, it recurses into `node.left`; otherwise it recurses into `node.right`. If it ever hits `None`, the value isn't in the tree.
- `insert(node, data)` follows the same left/right logic to find the correct empty spot, then creates a new `TreeNode` there. Note that it returns `node` at the end and reassigns `node.left`/`node.right` — this is how the new node gets "attached" back into the tree even though the function is recursive.
- The three traversal functions all use recursion and differ only in **when** they print the current node relative to visiting its children — this small ordering change is what produces sorted output (in-order), a root-first copyable structure (pre-order), or a children-first deletable structure (post-order).
- In the example, values `13, 7, 15, 3, 8, 14, 19, 18` are wired together into a tree, `10` is inserted, and an in-order traversal confirms the tree stays sorted: `3, 7, 8, 10, 13, 14, 15, 18, 19`.

### Run it
```bash
python bst.py
```
