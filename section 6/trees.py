# type: ignore

from collections import deque


class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self, root_val=None):
        self.root = Node(root_val) if root_val is not None else None

    def preorder(self):
        def _preorder(node):
            if not node:
                return
            result.append(node.val)
            _preorder(node.left)
            _preorder(node.right)

        result = []
        _preorder(self.root)
        return result

    def inorder(self):
        def _inorder(node):
            if not node:
                return
            _inorder(node.left)
            result.append(node.val)
            _inorder(node.right)

        result = []
        _inorder(self.root)
        return result

    def postorder(self):
        def _postorder(node):
            if not node:
                return
            _postorder(node.left)
            _postorder(node.right)
            result.append(node.val)

        result = []
        _postorder(self.root)
        return result

    def levelorder(self):
        if not self.root:
            return []
        result = []
        queue = deque([self.root])
        while queue:
            node = queue.popleft()
            result.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result


# manually building this tree:
#
#        10
#       /  \
#      5    20
#     / \     \
#    8   2     15
#

tree = BinaryTree(10)
tree.root.left = Node(5)
tree.root.right = Node(20)
tree.root.left.left = Node(8)
tree.root.left.right = Node(2)
tree.root.right.right = Node(15)

print("preorder:", tree.preorder())
print("inorder:", tree.inorder())
print("postorder:", tree.postorder())
print("levelorder:", tree.levelorder())
