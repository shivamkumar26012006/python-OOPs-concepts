class Student:
    def __init__(self,name,roll,marks):
        self.name = name 
        self.roll = roll
        self.marks = marks
    def show_details(self):
        return f"name = {self.name},roll = {self.roll},marks = {self.marks}"
student_list = []
with open("students.txt","w+") as f:
    data = "Amit,101,88 \nRiya,102,91 \nkaran,103,79"
    f.write(data)
    f.seek(0)
    for line in f:
        parts = line.strip().split(",")
        obj = Student(parts[0],parts[1],parts[2])
        student_list.append(obj)
def count_stu(var_list):
  count = 0
  for el in var_list:
    print(el.show_details())
    count += 1
  return count  
c = count_stu(student_list)
print(c)
def no_passstudnet(var_list):
   count = 0
   for el in var_list:
      if int(el.marks) > 33 :
         count += 1
   return count
data = no_passstudnet(student_list)
print(data)
def avg_marks(var_list):
   total = 0
   count = 0
   for el in var_list:
      total += int(el.marks)
      count += 1
   return total/count
sto = avg_marks(student_list)
print(sto)
def highest_marks(var_list):
   Name = None
   high = -1
   for el in var_list:
      if int(el.marks) > high:
         Name = el.name
         high = int(el.marks)
   return Name,high
hig = highest_marks(student_list)
print(hig) 
with open("final_report.txt","w+") as f:
   for el in student_list:
      f.write(f"{el.show_details()} \n")    # OR f.write(el.show_details() + "\n")
      
  