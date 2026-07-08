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


if __name__ == "__main__":
    postfix_expression = input("Enter postfix expression (e.g. ab+c*): ")

    root = construct_expression_tree(postfix_expression)

    print("\nPrefix Expression:")
    prefix(root)

    print("\n\nInfix Expression:")
    infix(root)

    print("\n\nPostfix Expression:")
    postfix(root)
