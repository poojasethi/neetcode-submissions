"""
Approach #1:
Initialize max_area=0.
Iterate through grid until we find the first 1 (start of an island). Once we find a start,
do a DFS/BFS to count the area of adjacent land. Update max_area once we have finished
exploring this island. Then continue until we find the start of the next island, and repeat.

Time: O(m x n)
Space: O(m x n)
"""

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        max_area = 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    area = self.bfs(grid, (i, j))
                    max_area = max(max_area, area)
        
        return max_area
    
    def bfs(self, grid: List[List[int]], start: Tuple[int, int]) -> int:
        stack = []

        i, j = start[0], start[1]
        stack.append((i, j))
        grid[i][j] = 0  # Mark current positiion as visited.
        area = 1

        while stack:
            i, j = stack.pop()
            neighbors = [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]
            for neighbor in neighbors:
                n_i, n_j = neighbor
                if 0 <= n_i < len(grid) and 0 <= n_j < len(grid[0]):
                    if grid[n_i][n_j] == 1:
                        stack.append((n_i, n_j))
                        grid[n_i][n_j] = 0
                        area += 1
        return area
        
