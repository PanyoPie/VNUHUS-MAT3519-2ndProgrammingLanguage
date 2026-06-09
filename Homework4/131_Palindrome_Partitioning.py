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