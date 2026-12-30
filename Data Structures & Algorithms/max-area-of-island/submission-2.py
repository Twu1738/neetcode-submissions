class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        ROWS, COLS = len(grid), len(grid[0])
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        maxArea = 0

        # returns the area of the island starting at (r, c)
        def bfs(r, c):
            q = deque()
            grid[r][c] = 0
            q.append((r, c))
            area = 1

            while q:
                row, col = q.popleft()
                for dr, dc in directions:
                    nr, nc = row + dr, col + dc
                    if (nr >= ROWS or nc >= COLS
                    or nr < 0 or nc < 0 or grid[nr][nc] == 0):
                        continue
                    area += 1
                    q.append((nr, nc))
                    grid[nr][nc] = 0

            return area

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    maxArea = max(maxArea, bfs(r, c))

        return maxArea