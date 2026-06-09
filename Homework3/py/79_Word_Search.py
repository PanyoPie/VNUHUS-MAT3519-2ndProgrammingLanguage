class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])

        def recur(l, i, j):
          if l == len(word):
            return True
          
          if not (0 <= i < m and 0 <= j < n):
            return False

          if board[i][j] != word[l]:
            return False
          
          temp = board[i][j]
          board[i][j] = ""

          if (
            recur(l + 1, i + 1, j) or 
            recur(l + 1, i, j + 1) or 
            recur(l + 1, i - 1, j) or 
            recur(l + 1, i, j - 1)
          ):
            return True
          
          board[i][j] = temp
          return False
        
        for i in range(m):
          for j in range(n):
            if recur(0, i, j):
              return True
        
        return False