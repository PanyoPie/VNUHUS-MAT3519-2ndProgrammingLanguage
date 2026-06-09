class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        t = 0
        for i in range(1, len(prices)):
            if prices[i - 1] < prices[i]:
                t += prices[i] - prices[i - 1]
        
        return t

class Solution:
    def intToRoman(self, num: int) -> str:
        M = ["", "M", "MM", "MMM"]
        C = ["", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM"]
        X = ["", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"]
        I = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]

        return M[num // 1000] + C[(num % 1000) // 100] + X[(num % 100) // 10] + I[num % 10]

class Solution:
    def sortByBits(self, arr: List[int]) -> List[int]:
        arr.sort(key=lambda x: (bin(x).count("1"), x))
        return arr

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = strs[0]
        l = len(prefix)

        for s in strs[1:]:
            while prefix != s[:l]:
                l -= 1
                if l == 0:
                    return ""
            
                prefix = prefix[:l]
        
        return prefix

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        a = []
        l = len(nums)

        for i in range(l):
            if i != 0 and nums[i] == nums[i - 1]:
                continue
            
            j = i + 1
            k = l - 1

            while j < k:
                t = nums[i] + nums[j] + nums[k]

                if t > 0:
                    k -= 1
                elif t < 0:
                    j += 1
                else:
                    a.append([nums[i], nums[j], nums[k]])
                    j += 1

                    while nums[j] == nums[j - 1] and j < k:
                        j += 1
        
        return a

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        c = [0, 0, "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
        a = []

        def recur(d, s):
            if not d:
                a.append(s)
                return
            
            digit = int(d[0])
            d = d[1:]

            for i in list(c[digit]):
                recur(d, s + i)
        
        recur(digits, "")

        return a

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        m = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        for i in s:
            if i in [")", "]", "}"]:
                if not stack:
                    return False
                
                prev = stack[-1]
                stack.pop()
                if prev != m[i]:
                    return False
            else:
                stack.append(i)
        
        return not len(stack)

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        a = []

        def recur(l, r, s):
            if len(s) == 2 * n:
                a.append(s)
                return
            
            if l < n:
                recur(l + 1, r, s + "(")
            
            if r < l:
                recur(l, r + 1, s + ")")

        recur(0, 0, "")

        return a

class Solution:
    def countAndSay(self, n: int) -> str:
        a = "1"
        
        for i in range(n - 1):
            tmp = ""
            c = 1
            char = a[0]

            for i in range(1, len(a)):
                if a[i] == char:
                    c += 1
                else:
                    tmp += str(c) + char
                    c = 1
                    char = a[i]

            tmp += str(c) + char
            a = tmp
    
        return a

class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        a = []
        l = len(candidates)

        def recur(i, b, t):
            if t == target:
                a.append(b.copy())
                return
            
            if t > target or i >= l:
                return
            
            b.append(candidates[i])
            recur(i, b, t + candidates[i])
            b.pop()
            recur(i + 1, b, t)

        recur(0, [], 0)
        return a

class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        l = 0
        r = n - 1

        lMax = 0
        rMax = 0
        t = 0

        while l < r:
          lMax = max(lMax, height[l])
          rMax = max(rMax, height[r])

          if lMax < rMax:
            t += lMax - height[l]
            l += 1
          else:
            t += rMax - height[r]
            r -= 1
          
        return t

class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1e9] * n
        dp[n - 1] = 0

        for i in range(n - 2, -1, -1):
          for j in range(1, nums[i] + 1):
            dp[i] = min(dp[i], 1 + dp[min(n - 1, i + j)])
        
        return dp[0]

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        minP = 0
        t = 0
        r = nums[0]

        for i in nums:
          t += i

          r = max(r, t - minP)
          minP = min(minP, t)
        
        return r

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        t = 0
        for i in nums:
          if t < 0:
            return False
          
          t = max(t, i)
          t -= 1
        
        return True

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0 for _ in range(n)] for _ in range(m)]
        dp[0][0] = 1

        for i in range(m):
          for j in range(n):
            if i == 0 or j == 0:
              dp[i][j] = 1
            else:
              dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
          
        return dp[m - 1][n - 1]

class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        if obstacleGrid[0][0] == 1:
          return 0
        
        obstacleGrid[0][0] = 1
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        for i in range(m):
          for j in range(n):
            if i == 0 and j == 0:
              continue

            if obstacleGrid[i][j] == 1:
              obstacleGrid[i][j] = 0
              continue

            if i == 0:
              obstacleGrid[i][j] = obstacleGrid[i][j - 1]
              continue
            
            if j == 0:
              obstacleGrid[i][j] = obstacleGrid[i - 1][j]
              continue
            
            obstacleGrid[i][j] = obstacleGrid[i - 1][j] + obstacleGrid[i][j - 1]
      
        return obstacleGrid[m - 1][n - 1]

class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        dp = [[0 for _ in range(n)] for _ in range(m)]
        dp[0][0] = grid[0][0]
        for i in range(m):
          for j in range(n):
            if i == 0 and j == 0:
              continue

            if i == 0:
              dp[i][j] = dp[i][j - 1] + grid[i][j]
              continue
            
            if j == 0:
              dp[i][j] = dp[i - 1][j] + grid[i][j]
              continue
            
            dp[i][j] = min(dp[i - 1][j] + grid[i][j], dp[i][j - 1] + grid[i][j])
        
        return dp[m - 1][n - 1]

class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

        for i in range(1, m + 1):
          dp[i][0] = i
        
        for j in range(1, n + 1):
          dp[0][j] = j
        
        for i in range(1, m + 1):
          for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
              dp[i][j] = dp[i - 1][j - 1]
            else:
              dp[i][j] = min(dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1]) + 1
        
        return dp[m][n]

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

class Solution:
    def isScramble(self, s1: str, s2: str) -> bool:
        m = {}
        
        def recur(a, b):
          if a == b:
            return True
          
          key = a + " " + b
          if key in m:
            return m[key]
          
          if sorted(a) != sorted(b):
            m[key] = False
            return False
          
          n = len(a)

          for i in range(1, n):
            if recur(a[:i], b[:i]) and recur(a[i:], b[i:]):
              m[key] = True
              return True
            
            if recur(a[:i], b[n - i:]) and recur(a[i:], b[:n - i]):
              m[key] = True
              return True
          
          m[key] = False
          return False
      
        return recur(s1, s2)

class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
          return -1

        total = 0
        start = 0
        
        for i in range(len(gas)):
          total += gas[i] - cost[i]

          if total < 0:
            start = i + 1
            total = 0
        
        return start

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

class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        n = len(s)
        r = []

        for i in range(1, 4):
          for j in range(1, 4):
            for k in range(1, 4):
              for l in range(1, 4):
                if i + j + k + l != n:
                  continue
                
                s1 = int(s[:i])
                s2 = int(s[i:(i + j)])
                s3 = int(s[(i + j):(i + j + k)])
                s4 = int(s[(i + j + k):])

                if not (s1 <= 255 and s2 <= 255 and s3 <= 255 and s4 <= 255):
                  continue
                
                t = f"{s1}.{s2}.{s3}.{s4}"
                if len(t) == n + 3:
                  r.append(t)
        
        return r

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        x, y, z = len(s1), len(s2), len(s3)
        if x + y != z:
          return False

        dp = [[False for _ in range(y + 1)] for i in range(x + 1)]
        dp[0][0] = True

        for i in range(1, x + 1):
          dp[i][0] = dp[i - 1][0] and s1[i - 1] == s3[i - 1]

        for i in range(1, y + 1):
          dp[0][i] = dp[0][i - 1] and s2[i - 1] == s3[i - 1]
        
        for i in range(1, x + 1):
          for j in range(1, y + 1):
            dp[i][j] = (
              (dp[i - 1][j] and s1[i - 1] == s3[i + j - 1]) or
              (dp[i][j - 1] and s2[j - 1] == s3[i + j - 1])
            )
        
        return dp[x][y]

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
      r = []

      def dfs(node, s, l):
        if not node:
          return
        
        l.append(node.val)
        s -= node.val

        if not node.left and not node.right and s == 0:
          r.append(l.copy())
        else:
          dfs(node.left, s, l)
          dfs(node.right, s, l)
        
        l.pop()
      
      dfs(root, targetSum, [])
      return r

"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""

class Solution:
    def connect(self, root):
      if not root:
        return None
      
      q = deque([root])
      while q:
        right = None

        for _ in range(len(q)):
          current = q.popleft()
          current.next, right = right, current

          if current.right:
            q.extend([current.right, current.left])

      return root

class Solution(object):
    def partition(self, s):
        d = collections.defaultdict(list)

        def recur(s):
          if not s:
            return [[]]

          if s in d:
            return d[s]

          ans = []
          for i in range(1, len(s) + 1):
            if s[:i] == s[:i][::-1]:
              for suf in recur(s[i:]):
                ans.append([s[:i]] + suf)

          d[s] = ans
          return ans
      
        return recur(s)

class Solution:
    def calculateMinimumHP(self, dungeon: List[List[int]]) -> int:
        m, n = len(dungeon), len(dungeon[0])
        dp = [[float("inf") for _ in range(n + 1)] for _ in range(m + 1)]
        dp[m - 1][n], dp[m][n - 1] = 1, 1
            
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                dp[i][j] = max(min(dp[i + 1][j], dp[i][j + 1]) - dungeon[i][j], 1)
        
        return dp[0][0]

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

class Solution:
    def numberToWords(self, num: int) -> str:
        def sub(num):
          digitString = ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
          teenString = ["Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"]
          tenString = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]
          
          result = ""
          if num > 99:
            result += digitString[num // 100] + " Hundred "
          
          num %= 100
          if num < 20 and num > 9:
            result += teenString[num - 10] + " "
          else:
            if num >= 20:
              result += tenString[num // 10] + " "
            num %= 10
            if num > 0:
              result += digitString[num] + " "
          
          return result

        if num == 0:
          return "Zero"
        
        bigString = ["Thousand", "Million", "Billion"]
        result = sub(num % 1000)
        num //= 1000
        
        for i in range(len(bigString)):
          if num > 0 and num % 1000 > 0:
            result = sub(num % 1000) + bigString[i] + " " + result

          num //= 1000
        
        return result.strip()

class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """

        n, m = len(board), len(board[0])
        d = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

        for i in range(n):
          for j in range(m):
            all = 0
            for dx, dy in d:
              ni, nj = i + dx, j + dy
              
              if 0 <= ni < n and 0 <= nj < m:
                if board[ni][nj] in [1, 2]:
                  all += 1

            if board[i][j] == 1:
              if all < 2 or all > 3:
                board[i][j] = 2
            else:
              if all == 3:
                board[i][j] = 3

        for i in range(n):
          for j in range(m):
            if board[i][j] == 2:
              board[i][j] = 0
            elif board[i][j] == 3:
              board[i][j] = 1

class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = cows = 0

        for i in range(len(secret)):
          if secret[i] == guess[i]:
            bulls += 1
        
        count = Counter(secret)

        for g in guess:
          if count[g] >= 1:
            cows += 1
            count[g] -= 1

        cows -= bulls

        return f"{bulls}A{cows}B"

class Solution:
    def bulbSwitch(self, n: int) -> int:
        return isqrt(n)

class Solution:
    def integerBreak(self, n: int) -> int:
        if n == 2:
          return 1
        
        if n == 3:
          return 2
        
        i = 1
        while n > 4:
          i *= 3
          n -= 3
        
        i *= n
        return i

