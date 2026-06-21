"""
Approach #1
Iterate through cells of the grid. When we see a '1', start a BFS/DFS from that position.
Mark all adjacent land as visited. When we have visited all land on the island, continue
iterating until we find the "start" of the next of the island.

* Time: O(m x n) - Finding island starts is O(m x n), visiting and island is also O(m x n)
* Space: (m x n) - Can keep track of visited cells with linear time complexity.

"""

from collections import deque

class Solution:

    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        num_islands = 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == '1':
                    # Perform BFS from this island, visiting
                    # all adjacent land
                    self.bfs(grid, (i, j))
                    num_islands += 1
                else:
                    continue
        
        return num_islands
            
    def bfs(self, grid: List[List[str]], start: Tuple[int, int]) -> None:
        queue = deque()

        i, j  = start[0], start[1]
        queue.append((i, j))
        grid[i][j] = '0' # Mark start position as visited.
        
        while queue:
            i, j = queue.popleft()
            neighbors = [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]
            for n_i, n_j in neighbors:
                # Check neighbor is valid
                if 0 <= n_i < len(grid) and 0 <= n_j < len(grid[0]):
                    if grid[n_i][n_j] == '1':
                        queue.append((n_i, n_j))
                        grid[n_i][n_j] = 1


        