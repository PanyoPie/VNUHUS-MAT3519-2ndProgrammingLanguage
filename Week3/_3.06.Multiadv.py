# Hoàn thiện hàm multiNum(a, b) theo yêu cầu trong đề bài
def multiNum(a, b): # a, b là kiểu list
  return list(map(int, list(str(int("".join(map(str, a))) * int("".join(map(str, b)))))))