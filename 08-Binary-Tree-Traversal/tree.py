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


if __name__ == "__main__":
    root = TreeNode('R')
    node_a = TreeNode('A')
    node_b = TreeNode('B')
    node_c = TreeNode('C')
    node_d = TreeNode('D')
    node_e = TreeNode('E')
    node_f = TreeNode('F')
    node_g = TreeNode('G')

    root.left = node_a
    root.right = node_b
    node_a.left = node_c
    node_a.right = node_d
    node_b.left = node_e
    node_b.right = node_f
    node_f.left = node_g

    print("Preorder Traversal: ")
    pre_order_traversal(root)

    print("\n\nInorder Traversal: ")
    in_order_traversal(root)

    print("\n\nPostorder Traversal:")
    post_order_traversal(root)
