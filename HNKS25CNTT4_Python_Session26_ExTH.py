from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name


    def display_info(self):
        print(f"Mã NV: {self.employee_id} | Họ tên: {self.name} | Loại: {self.type}")


    @abstractmethod
    def calculate_salary(self):
        pass


class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, base_salary, bonus):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus
        self.type = "Full-time"

    
    def calculate_salary(self):
        return self.base_salary + self.bonus
    

class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, working_hours, hourly_rate):
        super().__init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate
        self.type = "Part-time"

    
    def calculate_salary(self):
        return self.working_hours * self.hourly_rate
    

class InternEmployee(Employee):
    def __init__(self, employee_id, name, allowance):
        super().__init__(employee_id, name)
        self.allowance = allowance
        self.type = "Intern"


    def calculate_salary(self):
        return self.allowance
    

def display_employees(employees):
    if not employees:
        print("Danh sách hiện chưa có nhân viên nào")
        return
    
    print("--- DANH SÁCH NHÂN VIÊN ---")
    for employee in employees:
        employee.display_info()


def display_salaries(employees):
    if not employees:
        print("Danh sách hiện chưa có nhân viên nào")
        return
    
    print("--- BẢNG LƯƠNG NHÂN VIÊN ---")
    for employee in employees:
        salary = employee.calculate_salary()
        print(f"{employee.employee_id:<4} | {employee.name:<16} | Lương: {salary:,.0f} VND")

def main():
    employees = [
        FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
        PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
        InternEmployee("E003", "Le Van C", 3000000)
    ]
    
    while True:
        choice = input('''
=== EMPLOYEE SALARY MANAGER ===
1. Xem danh sách nhân viên
2. Tính lương toàn bộ nhân viên
3. Thoát chương trình
================================
Chọn chức năng (1-3): ''').strip()
        
        match choice:
            case "1":
                display_employees(employees)

            case "2":
                display_salaries(employees)

            case "3":
                print("Cảm ơn bạn đã sử dụng Employee Salary Manager!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập 1-3")


main()
