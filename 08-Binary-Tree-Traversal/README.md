# Binary Tree Traversal

## Concept

A **binary tree** is a hierarchical data structure where each node has at most two children, referred to as the `left` and `right` child. Unlike a Binary *Search* Tree, a plain binary tree has **no ordering rule** — nodes can be arranged however you like. This example builds a general-shape binary tree and shows the three classic ways to visit ("traverse") every node in it.

Think of the tree as a family tree or an organization chart: you start at the top (the root) and need a systematic way to visit every single person exactly once. Traversal order determines whether you look at a person before their subordinates, after them, or somewhere in between.

**The three depth-first traversal orders:**

1. **Pre-order (Node → Left → Right):** Visit the current node first, then dive into the left subtree, then the right subtree. Useful for creating a copy of the tree, since parents are always processed before children.
2. **In-order (Left → Node → Right):** Fully explore the left subtree, then visit the current node, then explore the right subtree. On a plain binary tree (like this one) it doesn't have special meaning, but on a *Binary Search Tree* this order produces sorted output.
3. **Post-order (Left → Right → Node):** Fully explore both subtrees before visiting the current node. Useful for tasks like deleting a tree, since children are cleaned up before their parent.

All three are **depth-first** traversals — they dive as deep as possible down one branch before backtracking, in contrast to a **breadth-first** traversal (like BFS on graphs), which visits nodes level by level.

**Complexity:**

| Operation | Time Complexity | Explanation |
|-----------|------------------|-------------|
| Any traversal | O(n) | Every node is visited exactly once |

- **Space Complexity:** O(h), where `h` is the height of the tree, due to the recursive call stack. In the worst case (a completely lopsided tree), this becomes O(n); in a balanced tree, it's O(log n).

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
```

**Walkthrough of the code:**
- `TreeNode` is a simple container holding `data` and `left`/`right` child pointers.
- Each traversal function is recursive and shares the exact same base case: `if node is None: return` — this stops the recursion once you fall off the bottom of the tree.
- The only difference between the three functions is the **position** of the `print(node.data, ...)` line relative to the two recursive calls — that single line placement change is what defines pre-order vs. in-order vs. post-order.
- The example builds this tree:

```
            R
          /   \
         A     B
        / \   / \
       C   D E   F
                 /
                G
```

- **Pre-order** output: `R, A, C, D, B, E, F, G`
- **In-order** output: `C, A, D, R, E, B, G, F`
- **Post-order** output: `C, D, A, E, G, F, B, R`

### Run it
```bash
python tree.py
```
