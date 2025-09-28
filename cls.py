class Student:

    count = 0
    total_gpa = 0

    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        Student.count += 1 #whenever we create a student object, increase count by 1
        Student.total_gpa += gpa

    #instance method
    def get_info(self):
        return f"{self.name} | {self.gpa}"
    
    #classmethod
    @classmethod
    def get_count(cls):
        return f"Total # of students: {cls.count}"
    
    @classmethod
    def get_average_gpa(cls):
        if cls.count == 0:
            return 0
        else:
            return f"{cls.total_gpa / cls.count:.2f}"

student1 = Student("Peter Nyagol", 3.5)
student2 = Student("Joan Winga", 3.)
student3 = Student("Vivian Nanjala", 3.2)

print(Student.get_count())
print(Student.get_average_gpa())