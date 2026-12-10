"""Problem 2: Tree traversals on the 31-node perfect binary tree from the image."""
from collections import deque


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def build_tree(total=31):
    """Nodes are numbered level by level: children of k are 2k and 2k+1."""
    nodes = {k: Node(k) for k in range(1, total + 1)}
    for k, node in nodes.items():
        node.left = nodes.get(2 * k)
        node.right = nodes.get(2 * k + 1)
    return nodes[1]


def preorder(node, out):            # Root -> Left -> Right
    if node:
        out.append(node.value)
        preorder(node.left, out)
        preorder(node.right, out)
    return out


def inorder(node, out):             # Left -> Root -> Right
    if node:
        inorder(node.left, out)
        out.append(node.value)
        inorder(node.right, out)
    return out


def postorder(node, out):           # Left -> Right -> Root
    if node:
        postorder(node.left, out)
        postorder(node.right, out)
        out.append(node.value)
    return out


def level_order(root):              # Breadth-first using a queue
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        out.append(node.value)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return out


if __name__ == "__main__":
    root = build_tree()
    print("Pre-order   :", *preorder(root, []))
    print("In-order    :", *inorder(root, []))
    print("Post-order  :", *postorder(root, []))
    print("Level-order :", *level_order(root))
