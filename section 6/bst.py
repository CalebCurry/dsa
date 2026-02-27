# type: ignore


class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


class BST:
    def __init__(self, items=None):
        self.root = None
        if items:
            for item in items:
                self.insert(item)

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

    def insert(self, val):

        def _insert(node):
            if not node:
                return Node(val)
            if val < node.val:
                node.left = _insert(node.left)
            elif val > node.val:
                node.right = _insert(node.right)
            return node

        self.root = _insert(self.root)

    def search(self, val):

        def _search(node):
            if not node:
                return False
            if val == node.val:
                return True
            elif val < node.val:
                return _search(node.left)
            else:  # val > node.val
                return _search(node.right)

        return _search(self.root)


tree = BST([5, 2, 3, 54, 23, 6577, 899, 12, -32, 434, -4, -87, 76])
print(tree.root.val, tree.root.left.val, tree.root.left.right.val)
print(tree.search(3), tree.search(2), tree.search(5), tree.search(4))

print(
    "inorder:", tree.inorder()
)  # [-87, -32, -4, 2, 3, 5, 12, 23, 54, 76, 434, 899, 6577]
