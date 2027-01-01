class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])

        def dfs(r, c):
            if (r < 0 or c < 0 or r == ROWS or c == COLS
            or board[r][c] != "O"):
                return
            board[r][c] = "S"
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        # top and bottom rows
        for c in range(COLS):
            dfs(0, c)
            dfs(ROWS - 1, c)

        # left and right columns
        for r in range(ROWS):
            dfs(r, 0)
            dfs(r, COLS - 1)

        for r in range(ROWS):
            for c in range(COLS):
                board[r][c] = "O" if board[r][c] == "S" else "X"