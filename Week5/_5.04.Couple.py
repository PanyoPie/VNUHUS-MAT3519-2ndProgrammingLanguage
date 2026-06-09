def findCouple(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = file.read().strip().split()
        
        for word1 in data:
            for word2 in data:
                if word1 != word2 and word1 == word2[::-1]:
                    return tuple(sorted([word1, word2]))