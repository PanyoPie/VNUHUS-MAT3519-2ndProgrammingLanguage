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