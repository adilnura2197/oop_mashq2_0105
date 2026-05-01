class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def work(self):
        print("Xodim ishlamoqda")


class Manager(Employee):
    def __init__(self, name, salary, department, team_size):
        super().__init__(name, salary)
        self.department = department
        self.team_size = team_size

    def work(self):
        super().work()
        print(f"Bo‘lim: {self.department}")

    def manage(self):
        print(f"{self.team_size} ta odamni boshqaradi")


m1 = Manager("Ali", 5000, "IT", 10)

m1.work()
m1.manage()
