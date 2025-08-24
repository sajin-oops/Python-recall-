class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
my_person = Person("Sky White",22)
my_person.display_info()

'''
O/P

Name: Sky White
Age: 22

'''
