class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        edges = []
        for c in range(COLS):
            if board[0][c] == "O":
                edges.append((0, c))
            if board[ROWS - 1][c] == "O":
                edges.append((ROWS - 1, c))
        
        for r in range(ROWS):
            if board[r][0] == "O":
                edges.append((r, 0))
            if board[r][COLS - 1] == "O":
                edges.append((r, COLS - 1))

        def dfs(r, c):
            board[r][c] = "S"
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (nr < 0 or nc < 0 or nr == ROWS or nc == COLS or board[nr][nc] != "O"):
                    continue
                dfs(nr, nc)

        for row, col in edges:
            dfs(row, col)

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "S":
                    board[r][c] = "O"