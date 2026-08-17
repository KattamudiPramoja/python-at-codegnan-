class Person: 
    #attributes
    def __init__(self,name:str="Pramoja",age:int=19,id:str="s1"):
        self.name = name
        self.age = age
        self.id = id
        pass
class student(Person):
    def __init__(self):
        super().__init__()
        self.student_id = 12345
    pass
class Employee(Person):
    def __init__(self):
        super().__init__()
        self.employee_id = "e1"
    pass
class University(student, Employee):#Multiple inheritance
    #attributes
    def __init__(self):
        super().__init__()
        self.university_name = "JNT University"
        self.course ="B-TECH,ECE,EEE"
    pass
