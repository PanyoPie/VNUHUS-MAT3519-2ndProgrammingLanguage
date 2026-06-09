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