class Student:
    def study(self):
        print("Student is studying")
s1 = Student()
s1.name = "Teja"
s1.age = 21
print(f"{s1.name} age is {s1.age}")
s1.study()