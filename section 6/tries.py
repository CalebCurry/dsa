class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]

        node.is_word = True

    def search(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                return False

            node = node.children[char]

        if node.is_word:
            return True
        return False

    def startsWith(self, prefix):
        node = self.root

        for char in prefix:
            node = node.children.get(char)
            if not node:
                return False

        return True


prefix_tree = Trie()
prefix_tree.insert("dog")
prefix_tree.insert("do")

print(prefix_tree.root.is_word, prefix_tree.root.children.keys())
print(
    prefix_tree.root.children["d"].is_word,
    prefix_tree.root.children["d"].children.keys(),
)
print(
    prefix_tree.root.children["d"].children["o"].is_word,
    prefix_tree.root.children["d"].children["o"].children.keys(),
)
print(
    prefix_tree.root.children["d"].children["o"].children["g"].is_word,
    prefix_tree.root.children["d"].children["o"].children["g"].children.keys(),
)

print(prefix_tree.search("dpg"))
print(prefix_tree.startsWith("do"))
