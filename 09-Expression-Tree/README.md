# Expression Tree

## Concept

An Expression Tree is a binary tree used to represent an arithmetic (or logical/boolean) expression. Each **leaf node** holds an operand (a variable or number), and each **internal node** holds an operator (`+`, `-`, `*`, `/`, `^`). The structure of the tree naturally encodes the order of operations, so it can be converted into **prefix**, **infix**, or **postfix** notation just by choosing a different traversal order.

- **Infix:** the "normal" way humans write math, with the operator between operands, e.g. `(a + b) * c`.
- **Prefix (Polish notation):** operator comes before its operands, e.g. `* + a b c`.
- **Postfix (Reverse Polish notation):** operator comes after its operands, e.g. `a b + c *`. This is the format calculators and compilers often prefer, because it can be evaluated with a simple stack and requires no parentheses.

**Building the tree from a postfix expression:**

This is done using a **stack**:
1. Scan the postfix expression left to right, one character at a time.
2. If the character is an **operand**, push a new leaf node holding it onto the stack.
3. If the character is an **operator**, pop the **top two** nodes off the stack — the first pop is the `right` child, the second pop is the `left` child (since postfix lists the left operand first, it ends up deeper in the stack). Create a new node for the operator, attach those two as its children, and push this new subtree back onto the stack.
4. After scanning the entire expression, exactly one node remains on the stack — that's the root of the completed expression tree.

**Reading the tree back out (traversals):**
- **Prefix** = Node → Left → Right
- **Infix** = Left → Node → Right (with parentheses added around operator subtrees to preserve the correct order of operations)
- **Postfix** = Left → Right → Node

**Complexity:**

| Operation | Time Complexity | Explanation |
|-----------|------------------|-------------|
| Building the tree | O(n) | Each of the `n` characters is pushed/popped from the stack at most once |
| Any traversal (prefix/infix/postfix) | O(n) | Every node is visited exactly once |

- **Space Complexity:** O(n) for the tree structure itself, plus O(h) for the traversal recursion stack (where `h` is the tree height).

## Code

```python
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def is_operator(ch):
    return ch in ['+', '-', '*', '/', '^']


def construct_expression_tree(postfix):
    stack = []

    for ch in postfix:
        if not is_operator(ch):
            stack.append(Node(ch))
        else:
            right = stack.pop()
            left = stack.pop()

            node = Node(ch)
            node.left = left
            node.right = right

            stack.append(node)
    return stack.pop()


def prefix(root):
    if root:
        print(root.value, end=" ")
        prefix(root.left)
        prefix(root.right)


def infix(root):
    if root:
        if is_operator(root.value):
            print("(", end="")

        infix(root.left)
        print(root.value, end="")
        infix(root.right)

        if is_operator(root.value):
            print(")", end="")


def postfix(root):
    if root:
        postfix(root.left)
        postfix(root.right)
        print(root.value, end=" ")
```

**Walkthrough of the code:**
- `is_operator(ch)` is a small helper that checks whether a character is one of the five supported operators — everything else is treated as an operand.
- `construct_expression_tree(postfix)` implements the stack-based build process described above: operands become leaf nodes pushed straight onto the stack, and operators pop the two most recent nodes to become their children before the new subtree goes back on the stack.
- `prefix`, `infix`, and `postfix` are recursive traversals, identical in spirit to a normal binary tree traversal, except `infix` additionally wraps operator subtrees in parentheses so the printed expression preserves the correct order of operations.
- For the postfix input `ab+c*`, the tree built looks like:

```
      *
     / \
    +   c
   / \
  a   b
```

- This produces **Prefix:** `* + a b c`, **Infix:** `((a+b)*c)`, and **Postfix:** `a b + c *`.

### Run it
```bash
python expression_tree.py
```
You'll be prompted to enter a postfix expression, e.g. `ab+c*`.
