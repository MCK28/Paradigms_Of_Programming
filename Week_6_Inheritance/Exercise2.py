class Person:
    def __init__(self, firstname, lastname, age):
        self.firstname = firstname
        self.lastname = lastname
        self.age = age

    def person_info(self):
        print(f"Name: {self.firstname} {self.lastname}, Age: {self.age}")

class Student(Person):
    pass

student1 = Student("Mehmet", "Koldemir", 19)
student1.person_info()
