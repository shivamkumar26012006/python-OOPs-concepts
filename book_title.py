class Book:
    def __init__(self,title,auther,price):
        self.title = title
        self.auther = auther
        self.price = price
    def book_details(self):
        return f"title = {self.title},auther = {self.auther},price = {self.price}"
type(self.price)
data_list = []
with open("books.txt","w+") as f:
    data = "python basics,Rav kumar,350 \nData structure,s. sharma,420 \nMachine,Learning,A. Das,550"
    f.write(data)
    f.seek(0)
    for line in f:
        line_el_list = line.strip().split(",")
        obj = Book(line_el_list[0],line_el_list[1],line_el_list[2])
        data_list.append(obj)
with open("book_summary.txt","w+") as f:
    for el in data_list:
       print(el.book_details())
       f.write(el.book_details())