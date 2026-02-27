# type: ignore


class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.height = 0


class AVLTree:
    def __init__(self, items=None):
        self.root = None
        if items:
            for item in items:
                self.insert(item)

    def _height(self, node):
        if not node:
            return -1
        return node.height

    def _balance_factor(self, node):
        # positive -> right heavy
        # negative -> left heavy
        return self._height(node.right) - self._height(node.left)

    def _update_height(self, node):
        node.height = 1 + max(self._height(node.right), self._height(node.left))

    def _rotate_left(self, node):
        # right child becomes new parent
        # parent becomes the new left child
        # original right child's left child becomes the original parent's right child
        new_parent = node.right
        orphan = new_parent.left
        new_parent.left = node
        node.right = orphan
        self._update_height(node)
        self._update_height(new_parent)
        return new_parent

    def _rotate_right(self, node):
        # left child becomes new parent
        # parent becomes the new right child
        # original left child's right child becomes the original parent's left child
        new_parent = node.left
        orphan = new_parent.right
        new_parent.right = node
        node.left = orphan
        self._update_height(node)
        self._update_height(new_parent)
        return new_parent

    def _rebalance(self, node):
        bf = self._balance_factor(node)

        # heavy on right
        if bf == 2:
            # which child caused it, < 0 (negative) is left heavy
            if self._balance_factor(node.right) < 0:
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        elif bf == -2:
            if self._balance_factor(node.left) > 0:
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)

        return node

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

    def __repr__(self):
        def _build(node, level=0, prefix="Root: "):
            if not node:
                return ""
            result = " " * (level * 4) + prefix + str(node.val) + "\n"
            if node.left or node.right:
                if node.left:
                    result += _build(node.left, level + 1, "L--- ")
                else:
                    result += " " * ((level + 1) * 4) + "L--- None\n"
                if node.right:
                    result += _build(node.right, level + 1, "R--- ")
                else:
                    result += " " * ((level + 1) * 4) + "R--- None\n"
            return result

        return _build(self.root)

    def insert(self, val):

        def _insert(node):
            if not node:
                return Node(val)
            if val < node.val:
                node.left = _insert(node.left)
            elif val > node.val:
                node.right = _insert(node.right)
            else:
                return node

            self._update_height(node)
            return self._rebalance(node)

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


tree = AVLTree([1, 2, 3, 4, 5, 6, 7])
print(tree)
