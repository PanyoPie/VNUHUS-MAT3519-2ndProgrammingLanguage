class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        m, n = len(matrix), len(matrix[0])

        s = 0

        for i in range(m):
          for j in range(n):
            matrix[i][j] = int(matrix[i][j])

            if matrix[i][j] != 0:
              if i != 0:
                matrix[i][j] += matrix[i - 1][j]

        for heights in matrix:
          stack = []

          for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
              idx, height = stack.pop()
              s = max(s, height * (i - idx))
              start = idx

            stack.append((start, h))
          
          for i, h in stack:
            s = max(s, h * (len(heights) - i))
          
        return s