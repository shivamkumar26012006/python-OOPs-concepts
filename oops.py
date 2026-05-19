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
    def grade(self):
        if(self.marks >= 80):
            print("A")
        elif(self.marks >= 60 and self.marks < 80):
            print("B")
        elif(self.marks >= 40 and self.marks < 60):
            print("C")
        else:
            print("F")
    def show_details(self):
        super().show_basics()
        print(f"roll = {self.roll},marks = {self.marks}")
class Teacher(Person):
    def __init__(self,name,age,department,employee_ID,subject_taught,salary):
        super().__init__(name,age,department)
        self.employee_ID = employee_ID
        self.subject_taught = subject_taught
        self.salary = salary
    def annual_salary(self):
        annual_salary = 12*self.salary
        return annual_salary
    def show_details(self):
        super().show_basics()
        print(f"employee_ID = {self.employee_ID},subject_taught = {self.subject_taught},salary = {self.salary}")
s1 = Student("shivam",21,"civil",90,17)   
s2 = Student("shayam",22,"mech",102,27)
t1 = Teacher("ramesh",32,"tech",12345,"maths",25000)
t2 = Teacher("prakash",36,"nontech",12346,"excel",30000)
t3 = Teacher("suresh",34,"core",12347,"dataanalyst",35000)
list = [s1,s2,t1,t2,t3]
def max_salary(var_list):  #function which gives max salary 
    maximum = None
    for p in var_list:
        if isinstance(p,Teacher):
            if maximum is None or p.salary > maximum.salary :
               maximum = p
    return maximum
max = max_salary(list)
if max :
    print(max.salary,max.name)   
else:
    print("max salary teacher is not found")
def avg_salary(var_list):     # function which gives avergae salary
    no_teacher = 0
    totalsalary = 0
    for el in var_list:
        if isinstance(el,Teacher):
            totalsalary += el.salary
            no_teacher += 1
    return totalsalary / no_teacher
Avg = avg_salary(list)
print(Avg)
def count_people(var_list):   #count of studnet and techer
    T = 0
    S = 0
    for el in var_list:
        if isinstance(el,Student):
            S += 1
        if isinstance(el,Teacher):
            T += 1
    return "total studnet :" , S ,"total teacher :" , T ,"total people :"  , S + T  
count = count_people(list)
print(count)
def people_name (var_list):    #list having all student tecaher name
    student_name_list = []
    teacher_name_list = []
    for p in var_list:
      if isinstance(p,Student):
          student_name_list.append(p.name)
      if isinstance(p,Teacher):
          teacher_name_list.append(p.name)
    return student_name_list , teacher_name_list
list_var = people_name(list)
print(list_var)
def above_marks(var_list):    #student having above 75 marks
    above_student_list = []
    for el in var_list:
        if isinstance(el,Student) and  el.marks > 75 :
            above_student_list.append(el.name)
    return above_student_list
above = above_marks(list)
if above :
    print(above)
else :
    print("such student is not found")
print(s1.grade())
print(t1.show_details())
print(t1.annual_salary())