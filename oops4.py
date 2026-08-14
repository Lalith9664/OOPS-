class employee:
    def __init__(self,basic_salary):
        self.basic_salary=basic_salary
class Developer(employee):
    def __init__(self,basic_salary,dev_bonus):
        super().__init__(basic_salary)
        self.dev_bonus=dev_bonus
    def calculate_salary(self):
        return self.basic_salary+self.dev_bonus
class Designer(employee):
    def __init__(self,basic_salary,des_bonus):
        super().__init__(basic_salary)
        self.des_bonus=des_bonus
    def calculate_salary(self):
        return self.basic_salary+self.des_bonus
class Manager(employee):
    def __init__(self,basic_salary,mgr_bonus):
        super().__init__(basic_salary)
        self.mgr_bonus=mgr_bonus
    def calculate_salary(self):
        return self.basic_salary+self.mgr_bonus
employees=[Developer(50000,10000),Designer(60000,12000),Manager(80000,15000)]
for emp in employees:
    print("Salary",emp.calculate_salary())