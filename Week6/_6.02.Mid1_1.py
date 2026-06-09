

def getTopWord(filename, n):
    '''
    Hàm trả lại danh sách (list) n từ có số lần nhiều nhất trong file văn bản filename.
    Trong file văn bản filename, mỗi từ phân cách nhau bởi dấu cách
    Danh sách kết quả được sắp xếp giảm dần theo thứ tự từ điển của các từ.
    Nếu 2 từ có tần số xuất hiện bằng nhau thì ưu tiên từ có thứ tự từ điển lớn hơn 
    (ví dụ 'd' > 'c' vì vậy nếu 'd' và 'c' có cùng số lần xuất hiện thì lấy 'd')
    Ví dụ, file văn bản có nội dung như sau: 
    "
    a b c a a a b c d f d a d a f g s g h f s s a
    a g h b c e f g m n j s a r t y y u v z x k l a   
    "
    
    danh sách các từ cùng số lần xuất hiện sắp xếp theo số lần xuất hiện giảm dần, từ giảm dần theo thứ tự từ điển như sau:
    
    [('a', 10), ('s', 4), ('g', 4), ('f', 4), ('d', 3), ('c', 3), ('b', 3), ('y', 2)
    , ('h', 2), ('z', 1), ('x', 1), ('v', 1), ('u', 1), ('t', 1), ('r', 1), ('n', 1)
    , ('m', 1), ('l', 1), ('k', 1), ('j', 1), ('e', 1)]
    
    Như vậy với n = 6, kết quả là
    
    ['s', 'g', 'f', 'd', 'c', 'a']
    
    
    Chú ý, file văn bản có nhiều dòng và không có ký tự unicode
    Nếu n > số từ thì kết quả là toàn bộ danh sách các từ.
    '''
    
    f = {}
    
    with open(filename, "r") as file:
        words = file.read().strip().split()
        
        for word in words:
            f[word] = f.get(word, 0) + 1
    
    a = [(a, b) for a, b in f.items()]
    a.sort(key=lambda x: (-x[1], [-ord(i) for i in x[0]]))
    
    return sorted(list(map(lambda x: x[0], a[:n])), key=lambda x: [-ord(i) for i in x])


def getVector(filename, topword):
    '''
        Hàm này trả lại danh sách (list) số nguyên tương ứng với vector biểu diễn văn bản trong file filename.
        phần tử thứ i trong danh sách là số lần từ topword[i] xuất hiện trong văn bản.
        
        ví dụ văn bản là 
        "
        a b c a a a b c d f d a d a f g s g h f s s a
        a g h b c e f g m n j s a r t y y u v z x k l a   
        "        
        
        
        topword = ['s', 'g', 'f', 'd', 'a']
        
        kết quả là: [4, 4, 4, 3, 10]
        
    '''
    f = {}
    
    with open(filename, "r") as file:
        words = file.read().strip().split()
        
        for word in words:
            f[word] = f.get(word, 0) + 1

    r = []
    for word in topword:
        r.append(f[word])

    return r

def getCosineSim(u, v):
    '''
        Phương thức tính cosine góc tạo bởi hai vector u, v
        
        cosine(u,v) = (u.v)/(||u||x||v||)
        
        ví dụ với u = [1,2,3,4], v = [1,2,1,1], kết quả làm tròn đến 5 chữ số là: 0.82808
    '''
    return sum(u[i] * v[i] for i in range(len(u))) / (sum([i**2 for i in u]) * sum([i**2 for i in v]))**0.5


def sinhTaylor(x, e):
    '''
     Viết chương trình tính sinh(x) theo khai triển Taylor,
     trong đó e là sai số để xác định  thời điểm dừng thuật toán,
     Thuật toán dừng lại tại số hạng Pi nếu |Pi - Pi-1| <= e 
     
     ví dụ x = 5.5, e = 0.00001 kết quả làm tròn đến 5 chữ số là: 122.34392
          nhưng với e = 0.5     kết quả làm tròn đến 5 chữ số là: 122.34289
     
    '''
    
    pre = x
    S = pre
    n = 1
    
    while True:
        cur = pre * x * x / ((2*n) * (2*n + 1))
        S += cur
    
        if abs(cur - pre) <= e:
            break
    
        pre = cur
        n += 1

    return S

'''
    Chú ý, các phương thức sẽ được gọi đến để chấm điểm, 
    do vậy bài nộp của sinh viên cần phải bỏ hết (hoặc comment #) các lệnh in ra màn hình
     
'''

def testDemo():
    print(getTopWord('text.txt', 5))
    print(getVector('text.txt', getTopWord('text.txt', 5)))
    
    print(round(getCosineSim([1,2,3,4], [1,2,1,1]), 5))
    
    print(round(sinhTaylor(5.5, 0.5),5))

'''
Bỏ comment lệnh testDemo() dưới đây để test chương trình, và comment lại lệnh đó khi nộp bài
'''
#testDemo()





























