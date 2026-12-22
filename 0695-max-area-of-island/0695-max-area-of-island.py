
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        maxi = 0

        for i in range(m):
            for j in range(n):

                if grid[i][j] == 1:
                    q = [(i, j)]
                    grid[i][j] = 0
                    count = 1

                    while q:
                        r, c = q.pop(0)

                        # Up
                        if r > 0 and grid[r-1][c] == 1:
                            grid[r-1][c] = 0
                            q.append((r-1, c))
                            count += 1

                        # Down
                        if r < m-1 and grid[r+1][c] == 1:
                            grid[r+1][c] = 0
                            q.append((r+1, c))
                            count += 1

                        # Left
                        if c > 0 and grid[r][c-1] == 1:
                            grid[r][c-1] = 0
                            q.append((r, c-1))
                            count += 1

                        # Right
                        if c < n-1 and grid[r][c+1] == 1:
                            grid[r][c+1] = 0
                            q.append((r, c+1))
                            count += 1

                    maxi = max(maxi, count)

        return maxi
