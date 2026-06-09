class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
      m, n = len(grid), len(grid[0])
      check = [[0 for _ in range(n)] for _ in range(m)]

      def dfs(i, j):
        if check[i][j]:
          return
        
        if grid[i][j] == "0":
          return

        check[i][j] = 1
        if i >= 1:
          dfs(i - 1, j)

        if j >= 1:
          dfs(i, j - 1)

        if i < m - 1:
          dfs(i + 1, j)

        if j < n - 1:
          dfs(i, j + 1)
      
      count = 0
      for i in range(m):
        for j in range(n):
          if not check[i][j] and grid[i][j] == "1":
            dfs(i, j)
            count += 1
      
      return count