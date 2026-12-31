class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid:
            return

        ROWS, COLS = len(grid), len(grid[0])
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        q = deque()

        # start from every treasure at once
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append((r, c))

        while q:
            row, col = q.popleft()
            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if nr >= ROWS or nc >= COLS or nr < 0 or nc < 0:
                    continue

                # can't improve it: wall, treasure or already reached
                if grid[nr][nc] <= grid[row][col] + 1:
                    continue

                grid[nr][nc] = grid[row][col] + 1
                q.append((nr, nc))