def read_cinema_from_file(fileName):
    """
    Hàm đọc file dữ liệu về rạp chiếu phim. Hàm này thực hiện việc đọc dữ liệu
    các rạp chiếu phim từ tệp có tên fileName có định dạng csv, 
    sau đó tạo ra các từ điển Cinema tương ứng và lưu vào một danh sách, 
    sau khi kết thúc việc đọc dữ liệu,
    hàm này trả lại một danh sách các từ điển rạp chiếu phim đã tạo được.
    
    Dữ liệu trong tệp fileName được lưu dưới dạng csv
    dòng đầu tiên là tên các thuộc tính của rạp: name,cid,investor
    các dòng tiếp theo, mỗi dòng chứa thông tin của 1 rạp, 
    mỗi thông tin cách nhau bởi 1 dấu phẩy ,
    Ví dụ: (4 dòng đầu của file csv)
    name,cid,investor
    Lotte Hải Phòng,SH-0008,JP
    Mega Thanh Hóa,BTB-0050,THAL
    Cinemax Hà Tĩnh,BTB-0056,VN
    
    output:[{'name': 'Lotte Hải Phòng', 'cid': 'SH-0008', 'investor': 'JP'},
            {'name': 'Mega Thanh Hóa', 'cid': 'BTB-0050', 'investor': 'THAL'},
            {'name': 'Cinemax Hà Tĩnh', 'cid': 'BTB-0056', 'investor': 'VN'}]
    """
    r = []
    with open(fileName, "r", encoding="utf-8") as file:
        data = file.readlines()[1:]
        
        for line in data:
            sub = line.strip().split(",")
            r.append(dict(
                name=sub[0],
                cid=sub[1],
                investor=sub[2]
            ))

    return r
    
def count_investor(cinema):
    """
    Hàm tính và trả về một từ điển số lượng cinema tương ứng với mỗi investor
    
    Ví dụ:
    intput: [{'name': 'Lotte Hải Phòng', 'cid': 'SH-0008', 'investor': 'JP'},
            {'name': 'Mega Thanh Hóa', 'cid': 'BTB-0050', 'investor': 'THAL'},
            {'name': 'Cinemax Hà Tĩnh', 'cid': 'BTB-0056', 'investor': 'VN'},
            {'name': 'CGV Lào Cai', 'cid': 'TB-0037', 'investor': 'THAL'},
            {'name': 'Lotte Hà Nội', 'cid': 'SH-0003', 'investor': 'JP'}]
    
    output: {'JP': 2, 'THAL': 2, 'VN': 1}
    """
    investors = list(map(lambda x: x["investor"], cinema))
    a = set(investors)
    
    d = {}
    for c in cinema:
        d[c["investor"]] = d.get(c["investor"], 0) + 1
        
    return d

def read_cinema_movies_from_file(fileName, cinema_list):
    
    """
    Hàm thực hiện việc đọc file số vé bán ra mỗi bộ phim được chiếu bởi mỗi rạp 
    để bổ sung thêm thông tin cho cinema_list. 
    Chú ý việc thêm thông tin cần đúng theo mã rạp (cid).
    Với mỗi từ điển trong cinema_list thêm một từ điển con với 
    khóa : 'value'
    giá trị: {'movie_name': số_lượt_xem,}
    
    fileName chứa thông tin về vé bán ra theo từng bộ phim
    được lưu dưới dạng csv
    Dòng đầu tiên là tên các thuộc tính của dữ liệu:
    cid,Mai,Đào phở piano,Golliza,Kung Fu Panda,B4S,Monkey Man,Dragon
    (mã rạp và tên các bộ phim tương ứng được chiếu trong tháng)
    Các dòng tiếp theo dữ liệu mỗi rạp được lưu trên 1 dòng bao gồm mã rạp và số vé bán ra 
    tương ứng với mỗi bộ phim
    
    Hàm trả về cinema_list sau khi đã cập nhật thêm thông tin
    
    Ví dụ: (3 dòng đầu của file csv)
    cid,Mai,Đào phở piano,Golliza,Kung Fu Panda,B4S,Monkey Man,Dragon
    SH-0008,1078,373,461,580,429,375,628
    BTB-0050,1194,399,564,619,637,448,469
    
output: [{'name': 'Lotte Hải Phòng',
  'cid': 'SH-0008',
  'investor': 'JP',
  'movies': {'Mai': 1078,
   'Đào phở piano': 373,
   'Golliza': 461,
   'Kung Fu Panda': 580,
   'B4S': 429,
   'Monkey Man': 375,
   'Dragon': 628}},
 {'name': 'Mega Thanh Hóa',
  'cid': 'BTB-0050',
  'investor': 'THAL',
  'movies': {'Mai': 1194,
   'Đào phở piano': 399,
   'Golliza': 564,
   'Kung Fu Panda': 619,
   'B4S': 637,
   'Monkey Man': 448,
   'Dragon': 469}}]
    """
    with open(fileName, "r", encoding="utf-8") as file:
        data = file.readlines()
        
        films = data[0].strip().split(",")[1:]
        
        for line in data[1:]:
            line = line.strip().split(",")
            cid = line[0]
            tickets = line[1:]

            for c in cinema_list:
                if c["cid"] == cid:
                    c["movies"] = dict(zip(films, map(int, tickets)))
    
    return cinema_list

def get_max_cinema(cinema_list):
    """
    Hàm thực hiện việc tính và trả về cid của cinema có tổng số vé bán ra là lớn nhất.
    cid đầu tiên có giá trị max (nếu có nhiều hơn 1 cid cùng giá số vé lớn nhất)
    """
    max_tickets = 0
    cinema = ""
    
    for c in cinema_list:
        total = sum(c["movies"].values())
        
        if total > max_tickets:
            max_tickets = total
            cinema = c["cid"]
    
    return cinema