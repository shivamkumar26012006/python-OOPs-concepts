class Person:
    def __init__(self,name,age,department):
        self.name = name 
        self.age = age 
        self.dept = department
    def show_basics(self):
        print(f"name = {self.name} , age = {self.age} , dept = {self.dept}")
class Student(Person):
    def  __init__(self,name,age,department,roll,marks):
        super().__init__(name,age,department)
        self.roll = roll
        self.marks = marks
    def show_details(self):
        super().show_basics()
        print(f"roll = {self.roll},marks = {self.marks}")
class Teacher(Person):
    def __init__(self,name,age,department,employee_ID,subject_taught,salary):
        super().__init__(name,age,department)
        self.employee_ID = employee_ID
        self.subject_taught = subject_taught
        self.salary = salary
    def show_details(self):
        super().show_basics()
        print(f"employee_ID = {self.employee_ID},subject_taught = {self.subject_taught},salary = {self.salary}")
people_list = []
with open("People.txt","w+") as f:
    data = "student,Amit,20,CSE,101,86  \nstudent,riya,21,EEE,102,74 \nteacher,Dr.Das,45,CSE,T204,PythonProgramming,85000  \nteacher,Dr.Roy,39,Maths,T117,Linearalgebra,78000 "
    f.write(data)
    f.seek(0)
    for line in f:
        data_list = line.strip().split(",")
        category = data_list[0].strip().lower()
        if category == "student" :
            obj = Student(data_list[1],data_list[2],data_list[3],data_list[4],data_list[5])
            people_list.append(obj)
        elif category == "teacher" :
            obj = Teacher(data_list[1],data_list[2],data_list[3],data_list[4],data_list[5])
            people_list.append(obj)  
print(people_list)  
with open("people_update","w") as f:
    for el in people_list:
        f.write(el.show_details() + "\n")           
        print(el.show_details())

