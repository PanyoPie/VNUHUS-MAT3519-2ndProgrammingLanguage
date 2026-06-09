from Ticket import Driver, Ticket


def read_driver_from_file(file_name):
    """
    Hàm đọc file dữ liệu về lái xe. Hàm này thực hiện việc đọc dữ liệu
    các lái xe từ tệp có tên file_name, sau đó tạo ra các đối tượng
    Driver tương ứng và lưu vào một danh sách, sau khi kết thúc việc đọc dữ liệu,
    hàm này trả lại một danh sách các lái xe đã tạo được.
    
    Dữ liệu trong tệp file_name được lưu dưới dạng csv
    dòng đầu tiên là tên các thuộc tính của lái xe: name,did,years
    các dòng tiếp theo, mỗi dòng chứa thông tin của 1 lái xe, mỗi thông tin cách nhau bởi 1 dấu phẩy ,
    Ví dụ:
    name,did,years
    Tô Hải Anh,D38834,4
    Đỗ Như Mai,B24836,7
    Phạm Như Mai,B56076,5
    
    output: list[Driver]
    
    CHÚ Ý ĐẾN KIỂU DỮ LIỆU CỦA TỪNG THUỘC TÍNH
    """
    r = []
    
    with open(file_name, "r", encoding="utf-8") as f:
      data = f.readlines()
      
      for line in data[1:]:
        sub = line.strip().split(",")
        r.append(Driver(sub[0], sub[1], int(sub[2])))

    return r

def read_ticket_from_file(file_name, list_drivers):
    """
    Hàm đọc file dữ liệu về các hóa đơn. Hàm này thực hiện việc đọc dữ liệu
    các hóa đơn từ tệp có tên file_name, sau đó tạo ra các đối tượng
    Ticket tương ứng và lưu vào một danh sách, sau khi kết thúc việc đọc dữ liệu,
    hàm này trả lại một danh sách các hóa đơn đã tạo được.
    
    file_name chứa thông tin về hóa đơn được lưu dưới dạng csv
    Dòng đầu tiên là tên các thuộc tính của dữ liệu:
    tid,did,date,stime,etime,ctype,num_c,vote
    tid: mã của hóa đơn
    did: mã của driver (lái xe) thực hiện hóa đơn đó.
    date: ngày tạo hóa đơn 
    stime: thời gian đón khách.
    etime: thời gian trả khách
    ctype: số ghế ngồi trên xe (tương ứng với num_seats)
    num_c: số hành khách trên chuyến xe(tương ứng với num_customers).
    vote: điểm đánh giá của khách hàng dành cho lái xe
    
    Lưu ý. thuộc tính driver của lớp Ticket là một đối tượng thuộc lớp Driver 
    có did tương ứng với did được cung cấp nêu trên. đối tượng này được lấy
    ra từ list_drivers có did tương ứng.
    
    Ví dụ:
    tid,did,date,stime,etime,ctype,num_c,vote
    28669,D45706,1,4,16,4,4,4
    71675,C78885,1,12,13,16,12,3
    10233,B53783,1,6,17,4,4,4
    
    output: list[Ticket]
    CHÚ Ý ĐẾN KIỂU DỮ LIỆU CỦA TỪNG THUỘC TÍNH
    """  
    r = []
    
    with open(file_name, "r", encoding="utf-8") as f:
      data = f.readlines()
      
      for line in data[1:]:
        sub = line.strip().split(",")

        for driver in list_drivers:
          if driver.did == sub[1]:
            r.append(Ticket(int(sub[0]), int(sub[2]), int(sub[3]), int(sub[4]), int(sub[5]), int(sub[6]), int(sub[7]), driver))
            break

    return r

def caculate_mean_absolute_deviation(list_tickets):
    """
    Tính chỉ số MAD (mean absolute deviation) về thời gian di chuyển của tất cả các hóa đơn.
    Thời gian di chuyển = end_time - start_time.
    Chỉ số MAD được tính theo công thức đề bài cung cấp.
    """
    r = 0
    cnt = 0
    
    for ticket in list_tickets:
      r += ticket.end_time - ticket.start_time
      cnt += 1
    
    avg = r / cnt
    rr = 0
    for ticket in list_tickets:
        rr += abs((ticket.end_time - ticket.start_time) - avg)
    
    return rr / cnt

def caculate_mean_salary_in_range(adate, bdate, list_tickets):
    """
    Tính và trả về giá trị trung bình của lương các lái xe làm việc trong khoảng thời gian
    từ adate đến bdate.
    Ví dụ: adate = 4, bdate = 20 
    => tính lương trung bình các lái xe có hóa đơn từ ngày 5 đến ngày 19 trong tháng.
    Lưu ý: không lấy 2 ngày adate và bdate.
    """
    d = set()
    for ticket in list_tickets:
      if adate < ticket.date < bdate:
        d.add(ticket.driver)
    
    r = sum(driver.get_salary() for driver in d) / len(d)
    return r

def caculate_mean_customer_by_client(list_tickets, client_type):
    """
    hàm trả về giá trị hành khách trung bình của tài xế có bằng là client_type
    Ví dụ client_type = D
    Trả về số hành khách trung bình mà những tài xế bằng D đã chở.
    
    """
    total = 0
    cnt = 0
    
    for t in list_tickets:
        if t.driver.get_client() == client_type:
            total += t.num_customers
            cnt += 1
    
    if cnt == 0:
        return 0
    
    return total / cnt

def caculate_mean_squared_error_vote(list_tickets, predict_vote):
    """
    Hàm tính và trả về giá trị MSE (Mean Square Error) của chỉ số vote dựa vào giá trị dự đoán.
    predict_vote là một danh sách các giá trị dự đoán điểm bình chọn (vote) cho các hóa đơn.
    Ví dụ predict_vote[i] là giá trị dự đoán vote cho hóa đơn thứ i trong danh sách list_tickets
    """
    if not list_tickets:
        return 0
    
    n = len(list_tickets)
    
    return sum((list_tickets[i].vote - predict_vote[i]) ** 2 for i in range(n)) / n

def find_cheated_driver(list_tickets):
    """
    Tồn tại 1 hóa đơn trong đó có 1 lái xe đã gian lận.
    Gian lận nghĩa là lái xe đó lái xe chở quá số người mà bằng lái có thể chở.
    Ví dụ lái xe bằng A lái xe chở 5 người. Lái xe bằng B lái xe chở 22 người.
    Chỉ tồn tại duy nhất 1 hóa đơn có 1 tài xế như vậy. 
    
    Tìm và trả về tên lái xe, id của lái xe, và số hành khách mà lái xe đã chở.
    output: (Tô Hải Anh, D38834, 32)
    
    client nằm một trong 5 loại sau A B C D E
        bằng loại A: dành cho xe <= 4 chỗ.
        bằng loại B: dành cho xe <= 7 chỗ.
        bằng loại C: dành cho xe <= 16 chỗ.
        bằng loại D: dành cho xe <= 29 chỗ.
        bằng loại E: dành cho xe <= 49 chỗ.
    
    """
    limit = {
        "A": 4,
        "B": 7,
        "C": 16,
        "D": 29,
        "E": 49
    }
    
    for t in list_tickets:
        client = t.driver.get_client()
        
        if t.num_customers > limit[client]:
            d = t.driver
            return (d.name, d.did, t.num_customers)
    
    return None

def get_top_driver_by_vote(list_tickets):
    """
    Trả về danh sách 10 id của các lái xe có số lượng điểm bình chọn trung bình (vote)
    cao nhất. Nêu có 2 lái xe có chung điểm bình chọn trung bình thì sắp xếp theo
    did.
    
    Oupput: [C61592, C65437, ... , D50518]
    """
    votes = {}
    cnt = {}
    
    for t in list_tickets:
        did = t.driver.did
        votes[did] = votes.get(did, 0) + t.vote
        cnt[did] = cnt.get(did, 0) + 1
    
    avg = {d: votes[d] / cnt[d] for d in votes}
    
    return sorted(avg, key=lambda x: (-avg[x], x))[:10]
