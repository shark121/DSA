class Node:
    def __init__(self):
        self.children = {}
        self.isEnd = False


class Trie:
    def __init__(self):
        self.root = Node()

    def add_word(self, word):
        curr = self.root

        for c in word:
            if c not in curr.children:
                curr.children[c] = Node()
                curr = curr.children[c]
        curr.isEnd = True

    def prefix(self, word):
        curr = self.root

        for c in word:
            if c not in curr.children:
                return False

        return True

    def has(self, word):
        curr = self.root

        for c in word:
            print(c)
            if c not in curr.children:
                return False
            curr = curr.children[c]

        return curr.isEnd


t = Trie()
t.add_word("oops")
print(t.has("oops"))
print(t.has("none"))
print(t.prefix("ooi"))
