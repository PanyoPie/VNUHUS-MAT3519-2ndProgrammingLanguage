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