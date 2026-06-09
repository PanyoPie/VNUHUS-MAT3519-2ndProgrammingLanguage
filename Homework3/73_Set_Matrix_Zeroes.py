class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        m, n = len(matrix), len(matrix[0])
        checkRow = checkCol = False

        for i in range(m):
          if not matrix[i][0]:
            checkCol = True
            break
        
        for i in matrix[0]:
          if not i:
            checkRow = True
            break
          
        for i in range(1, m):
          for j in range(1, n):
            if not matrix[i][j]:
              matrix[0][j] = matrix[i][0] = 0

        for i in range(1, m):
          for j in range(1, n):
            if not matrix[i][0] or not matrix[0][j]:
              matrix[i][j] = 0
        
        if checkCol:
          for i in range(m):
            matrix[i][0] = 0
        
        if checkRow:
          for j in range(n):
            matrix[0][j] = 0