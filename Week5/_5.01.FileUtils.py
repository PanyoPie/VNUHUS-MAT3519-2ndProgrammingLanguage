import os
from os.path import join

def searchInFiles(x, path):
    r = []
    files = os.listdir(path)
    
    for filename in files:
        with open(filename, "r", encoding="utf-8") as file:
            data = file.readlines()
            
            for line in data:
                if x in line:
                    r.append((join(path, filename), line))
                    break
    
    r.sort(key=lambda x: x[0])
    return r