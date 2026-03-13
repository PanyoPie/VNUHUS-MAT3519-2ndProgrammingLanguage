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