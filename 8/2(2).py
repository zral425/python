class Employee:
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def salary(self):
        return self.base_salary

    def show(self):
        print(f"{self.name}\t实发工资: {self.salary():.2f}")

class Manager(Employee):
    def __init__(self, name, base_salary, bonus):
        super().__init__(name, base_salary)
        self.bonus = bonus

    def salary(self):
        return self.base_salary + self.bonus

class Salesman(Employee):
    def __init__(self, name, base_salary, sales):
        super().__init__(name, base_salary)
        self.sales = sales

    def salary(self):
        return self.base_salary + self.sales * 0.05

def total_salary(employees):
    return sum(e.salary() for e in employees)

if __name__ == "__main__":
    staff = [
        Manager("张伟", 8000, 3000),
        Salesman("李娜", 5000, 60000),
        Manager("王强", 9500, 2000),
        Salesman("赵敏", 4500, 92000),
        Employee("陈静", 4000),
    ]

    for e in staff: 
        e.show()

    print(f"工资总额: {total_salary(staff):.2f}")