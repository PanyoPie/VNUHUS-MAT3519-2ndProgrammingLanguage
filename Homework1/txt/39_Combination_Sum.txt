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