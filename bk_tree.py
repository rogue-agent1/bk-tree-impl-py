"""BK-Tree — metric tree for fuzzy string matching."""
def levenshtein(a, b):
    m, n = len(a), len(b)
    dp = list(range(n + 1))
    for i in range(1, m + 1):
        prev, dp[0] = dp[0], i
        for j in range(1, n + 1):
            temp = dp[j]
            dp[j] = min(dp[j]+1, dp[j-1]+1, prev + (0 if a[i-1]==b[j-1] else 1))
            prev = temp
    return dp[n]

class BKNode:
    def __init__(self, word):
        self.word = word; self.children = {}

class BKTree:
    def __init__(self):
        self.root = None
    def insert(self, word):
        if not self.root: self.root = BKNode(word); return
        node = self.root
        while True:
            d = levenshtein(word, node.word)
            if d == 0: return
            if d not in node.children:
                node.children[d] = BKNode(word); return
            node = node.children[d]
    def query(self, word, max_dist):
        if not self.root: return []
        results = []; stack = [self.root]
        while stack:
            node = stack.pop()
            d = levenshtein(word, node.word)
            if d <= max_dist: results.append((node.word, d))
            for k, child in node.children.items():
                if d - max_dist <= k <= d + max_dist:
                    stack.append(child)
        return results

if __name__ == "__main__":
    tree = BKTree()
    words = ["book","back","cook","hook","look","bock","lock","mock","rack","rick"]
    for w in words: tree.insert(w)
    results = tree.query("bok", 1)
    found = [w for w,d in results]
    print(f"Fuzzy 'bok' (d<=1): {found}")
    assert "book" in found and "bock" in found
    print("All tests passed!")
