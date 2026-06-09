# Hoàn thiện hàm findUniq(a), tìm và trả lại giá trị xuất hiện duy nhất 1 lần trong danh sách a
def findUniq(a):
    '''
    Tìm phần tử xuất hiện đúng 1 lần trong danh sách.

    Ví dụ a = [1,2,3,2,3,1,4,5,4] phần tử cần tìm và trả về là 5
    
    '''
    
    m = {}
    for i in a:
        m.update({i: m.get(i, 0) + 1})
        
    for i, f in m.items():
        if f == 1:
            return i