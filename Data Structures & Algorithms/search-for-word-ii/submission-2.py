class TriNode:
    def __init__(self):
        self.children = {}
        self.word = None    # the full word, if one ends here

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TriNode()
        for word in words:
            cur = root
            for c in word:
                if c not in cur.children:
                    cur.children[c] = TriNode()
                cur = cur.children[c]
            cur.word = word

        rows, cols = len(board), len(board[0])
        res = []

        def dfs(r, c, parent):
            if (r < 0 or r >= rows or
                c < 0 or c >= cols or
                board[r][c] not in parent.children):
                return

            char = board[r][c]
            node = parent.children[char]

            if node.word:
                res.append(node.word)
                node.word = None    # so it's only found once

            board[r][c] = "*"       # mark as visited
            dfs(r + 1, c, node)
            dfs(r - 1, c, node)
            dfs(r, c + 1, node)
            dfs(r, c - 1, node)
            board[r][c] = char      # undo

            # nothing left to find below here, so prune it
            if not node.children:
                parent.children.pop(char)

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return res