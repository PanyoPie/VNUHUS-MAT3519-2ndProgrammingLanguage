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