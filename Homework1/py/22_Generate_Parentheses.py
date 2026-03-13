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