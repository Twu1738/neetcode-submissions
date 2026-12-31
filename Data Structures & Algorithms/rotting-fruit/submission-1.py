class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1

        ROWS, COLS = len(grid), len(grid[0])
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        res = 0
        q = deque()
        need = set()
        
        # find all the rotting fruit
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    need.add((r, c))
        
        # expand out from all the rotting fruit using bfs
        while q:
            if need:
                res += 1
            temp = len(q)
            for i in range(temp):
                row, col = q.popleft()
                for dr, dc in directions:
                    nr, nc = row + dr, col + dc
                    if (nr >= ROWS or nc >= COLS or nr < 0 or 
                    nc < 0 or grid[nr][nc] == 0 or grid[nr][nc] == 2):
                        continue

                    grid[nr][nc] = 2
                    need.remove((nr, nc)) 
                    q.append((nr, nc))

        return res if not need else -1