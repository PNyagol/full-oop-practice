class Company:

    class Employee:
        def __init__(self, name, position):
            self.name = name
            self.position = position
        

        def get_details(self):
            return f"{self.name} | {self.position}"



    def __init__(self, company_name):
        self.company_name = company_name
        self.employees = []
    
    def add_employee(self, name, position):
        new_employee = self.Employee(name, position)
        self.employees.append(new_employee)

    def list_employees(self):
        return [employee.get_details() for employee in self.employees]

company1 = Company("Rope Technologies")
company2 = Company("Mazingira Concept LTD")

company1.add_employee("Peter Nyagol", "CEO")
company1.add_employee("Steve Otieno", "CTO")
company1.add_employee("Joan Winga", "Accountant")
# print(company.list_employees())

company2.add_employee("Lucy Odero", "Mother")
company2.add_employee("Vincent Okumu", "Uncle")
company2.add_employee("Pauline Winga", "Sister-in-law")

for employee in company1.list_employees():
    print(employee)

print(".........................")

for employee in company2.list_employees():
    print(employee)