# Try It 2: Encapsulation - StudentRecord
class StudentRecord:
    def __init__(self, student_name):
        self.student_name = student_name
        self.__grades = []  # Private attribute

    def add_grade(self, grade):
        self.__grades.append(grade)
        return f"Grade {grade} added."

    def get_grades(self):
        return self.__grades


student = StudentRecord("Allen")
print(student.add_grade(90))
print(student.add_grade(85))
print(student.add_grade(92))
print("Grades:", student.get_grades())

# Testing encapsulation: direct access fails
try:
    print(student.__grades)
except AttributeError as e:
    print("Direct access blocked ->", e)

# Name mangling still allows access (not truly private)
print("Via name mangling:", student._StudentRecord__grades)