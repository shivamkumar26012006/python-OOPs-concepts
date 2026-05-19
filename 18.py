class Uni_people_info:
    def __init__(self,name,age,dept):
        self.name = name
        self.age = age
        self.dept = dept
class Student(Uni_people_info): 
    def __init__(self,roll,marks,name,age,dept): 
        self.roll = roll
        self.marks = marks
        super().__init__(name,age,dept)
    def grade(self):
        if ( self.marks >= 80):
            print(self.name,"have scored 'A' grade")
        elif ( self.marks >= 60 and self.marks < 80):
            print(self.name,"have scored 'B' grade")
        return self.grade
    def __str__(self):
        return f"Student(name = {self.name},age = {self.age},roll = {self.roll}, marks = {self.marks})"
class Teacher(Uni_people_info):  
    def __init__(self,employee_ID,subject_taught,salary,name,age,dept):
        self.employee_ID = employee_ID
        self.subject_taught = subject_taught
        self.salary = salary
        super().__init__(name,age,dept)
    def __str__(self):
        return f"Teacher(name = {self.name},age = {self.age},employee_ID = {self.employee_ID},subject_taught = {self.subject_taught},salary = {self.salary})"
S1 = Student(90,79,"shivam kumar",20,"civil")
T1 = Teacher(12345,"programming",25000,"vivek",42,"python")     
print(S1.grade())

                 
    