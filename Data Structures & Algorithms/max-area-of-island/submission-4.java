class Solution {
    private static final int[][] DIRECTIONS = {{1, 0}, {0, 1}, {-1, 0}, {0, -1}};

    public int maxAreaOfIsland(int[][] grid) {
        int maxArea = 0;

        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] == 1) {
                    maxArea = Math.max(maxArea, bfs(grid, r, c));
                }
            }
        }
        return maxArea;
    }

    private int bfs(int[][] grid, int r, int c) {
        Queue<int[]> q = new ArrayDeque<>();
        grid[r][c] = 0;
        q.offer(new int[]{r, c});
        int area = 1;

        while (!q.isEmpty()) {
            int[] cell = q.poll();

            for (int[] d : DIRECTIONS) {
                int nr = cell[0] + d[0];
                int nc = cell[1] + d[1];

                if (nr < 0 || nc < 0 || nr >= grid.length ||
                    nc >= grid[0].length || grid[nr][nc] == 0) {
                    continue;
                }
                area++;
                q.offer(new int[]{nr, nc});
                grid[nr][nc] = 0;
            }
        }
        return area;
    }
}