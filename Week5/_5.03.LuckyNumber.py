def findLuckyNumber(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = file.read().strip().split()
        
        for word in data:
            if word.isdigit() and sum(map(int, list(word))) % 5 == 0:
                return int(word)