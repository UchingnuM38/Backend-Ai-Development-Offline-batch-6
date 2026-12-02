# class Book:
#     def __init__(self,title,author,price = 500):
#         self.title = title
#         self.author = author
#         self.price = price
#     def info(self):
#         return(f"Title: {self.title},Author: {self.author},Price: {self.price}")
# my_book1 = Book("self improvement","Psychology of money",700)
# my_book2 = Book("Self learner","Rich dad poor dad")
# print(my_book1.info())
# print(my_book2.info())

# class Car:
#     def __init__(self,brand,speed = 0):
#         self.brand = brand
#         self.speed = speed
#     def accelerate(value):
#         value.speed += 1
#         print("car speed now-", value.speed)
#     def brake(self):
#         self.speed = self.speed
#         print( "Car stopped")
# car = Car("hondai", 50)

# car.accelerate()
# car.brake()

# class Mobile:
#     def __init__(self,brand,battery = 80):
#         self.brand = brand
#         self.battery = battery
#     def check_battery(self):
#         if (self.battery <= 20):
#             print("Batteru is low! Please charge it")
#         else :
#             print("charge is good")
# mobile = Mobile("vivo",10)
# mobile.check_battery()
    

# class Students :
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def show(self):
#         if (self.marks<=40):
#             print(self.name,"Failed")
#         else:
#             print(self.name,"Pass")
# student1 = Students("Uchingnu Marma",98)
# student2 = Students("Usaching Marma",68)
# student3 = Students("Umong Chowdhory",15)
# student1.show()
# student2.show()
# student3.show()

# class Rectangle:
#     def __init__(self,length,width):
#         self.length = length
#         self.width = width

#     def area(self):
#         return "Area: ",self.length * self.width
#     def perimeter(self):
#         return "Perimeter: ",2 * (self.length + self.width)
# rectangle1 = Rectangle(5,8)
# rectangle2 = Rectangle(7,10)

# print(rectangle1.area())
# print(rectangle1.perimeter())
# print(rectangle2.area())
# print(rectangle2.perimeter())


# class BankAccount:
#     def __init__(self,owner,balance = 0):
#         self.owner = owner
#         self.balance = balance
#     def deposit(self,amount):
#         self.balance += amount
#         print("Deposited: ",amount)
#         print("Current balance: ",self.balance)
#     def withdrawal(self,amount):
#         if (amount>self.balance):
#             print ("Insuffcient balance! ")
#         else:
#             self.balance -= amount
#             print("Withdrawed: ",amount)
#             print("Owner Balance: ",self.balance)
# account1 = BankAccount("Uchingnu Marma",60000)
# account2 = BankAccount("Usaching Marma",8900)

# print("account1")
# account1.deposit(7000)
# account1.withdrawal(10000000)
# print("account2")
# account2.deposit(40000)
# account2.withdrawal(8000)

# students = {"Rahim":78,"Salma":92,"Karim":35,"Nila":64}
# for name,marks in students.items():
#     print("Name:",name," ","Marks:",marks)

#     if (marks>=80):
#         grade = ("A+")
#     elif (marks>=60):
#         grade=("B")
#     elif(marks>=40):
#         grade=("C")
#     elif (marks<40):
#         grade=("Fail")
#     else:
#         print("Invalid!")
#     print(f"{name}: {marks}-{grade}")

# total = sum(students.values())
# avg = total/len(students)

# print("Total: ",total)
# print("Avarage: ",avg)

# highest_marks = 0
# highest_studets = ""

# if (marks>highest_marks):
#     highest_marks = marks
#     highest_studets = name
# print("highest marks: ",highest_marks)
# print("highest name: ",highest_studets)

# passed_students = []
# for name,marks in students.items():
#     if (marks>=40):
#         passed_students.append(name)
# print("Passed Students: ",passed_students)

# def get_grade(marks):
#     if marks>=80:
#         return "A+"
#     elif marks>=60:
#         return "B"
#     elif marks>=40:
#         return "C"
#     elif marks<40:
#         return "Fail"
#     else:
#         return "Invalied!"
# for name,marks in students.items():
#     grade = get_grade(marks)
#     print(f"{name}:{marks}-{grade}")

# recharge_amount = int(input())

# if recharge_amount >= 1000:
#     print("You will get 50% bonus")
# elif recharge_amount >= 500 :
#     print("You will get 25% bonus")
# elif recharge_amount >= 300:
#     print("You will get 15% bonus")
# elif recharge_amount >= 100:
#     print("You will get 7% bonus")
# elif recharge_amount >= 50:
#     print("You will get 5% bonus")
# elif recharge_amount >= 25:
#     print("You will get 2% bonus")
# else:
#     print("No offer available")

print("My name is Uchingu Maram")