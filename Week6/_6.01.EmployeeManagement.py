class Employee:
    def __init__(self,eid, name, year, basicSalary):
        self.eid = eid
        self.name = name
        self.year = year
        self.basicSalary = basicSalary
        
    def getSalary(self):
        return self.basicSalary
    

class Manager(Employee):
    # Nạp chồng phương thức  tính lương
    def getSalary(self):
        return self.basicSalary * 1.25
    
class DataScientist(Employee):
    
    # Hàm dựng thêm 1 đối project là số dự án  làm trong tháng
    def __init__(self,eid, name, year,basicSalary, project):
        super().__init__(eid, name, year, basicSalary)
        self.project = project
        
    # Nạp chồng phương thức tính lương
    def getSalary(self):
        return self.basicSalary * 1.2 + 1500 * self.project
    
    
class Developer(DataScientist):
    
    #Nạp chồng phương thức tính lương
    def getSalary(self):
        return self.basicSalary + 1000 * self.project
    


def loadEmploysFromFile(filename):
    '''
    Phương thức đọc danh sách các nhân viên từ filename, mỗi thông tin của nhân viên lưu trên từng dòng theo thứ tự sau:
    Mã nhân viên (xâu)
    Họ tên (xâu)
    Năm sinh (số nguyên)
    Mức lương cơ bản (số thực)
    Số dự án (số nguyên) (chỉ DataScientist và Developer có dòng này)
    
    
    Chú ý: 
    - Nếu Mã nhân viên bắt đầu bằng E thì  là nhân viên bình thường Employee
    - Nếu Mã nhân viên bắt đầu bằng M thì  là Quản lý Manager
    - Nếu Mã nhân viên bắt đầu bằng DS thì là nhà phân tích dữ liệu DataScientist
    - Nếu Mã nhân viên bắt đầu bằng DV thì là lập trình viên Developer
    
    Các nhân viên được đưa lần lượt vào danh sách employees, hàm sẽ trả về danh sách này.
    
    '''
    
    employees = []
    
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()
        
        while len(lines):
            if lines[0].startswith("E") or lines[0].startswith("M"):
                data = lines[:4]
                lines = lines[4:]
                
                class_ = Employee if data[0].startswith("E") else Manager
                employees.append(class_(data[0], data[1], data[2], float(data[3])))
            else:
                data = lines[:5]
                lines = lines[5:]
                
                class_ = Developer if data[0].startswith("DV") else DataScientist
                employees.append(class_(data[0], data[1], data[2], float(data[3]), int(data[4])))
                
    return employees