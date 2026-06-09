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