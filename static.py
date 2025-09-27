class Employee:

    def __init__(self, name, position):
        self.name = name
        self.position = position
    

    def get_info(self):
        return f"{self.name} | {self.position}"

    @staticmethod
    def is_valid_position(position):
        valid_position = ["CEO", "Manager", "Accountant", "CTO"]
        return position in valid_position # this is called membership opperator

print(Employee.is_valid_position("CTO"))
print(Employee.is_valid_position("CEO"))

employee1 = Employee("Peter Nyagol", "CEO")
employee2 = Employee("Joan Winga", "Wife")
employee3 = Employee("Lucy Odero", "Mother")

print(employee1.get_info())
print(employee2.get_info())
print(employee3.get_info())