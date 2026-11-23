
class Students :
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def show(self):
        if (self.marks<=40):
            print(self.name,"Failed")
        else:
            print(self.name,"Pass")
student1 = Students("Uchingnu Marma",98)
student2 = Students("Usaching Marma",68)
student3 = Students("Umong Chowdhory",15)
student1.show()
student2.show()
student3.show()

class Rectangle:
    def __init__(self,length,width):
        self.length = length
        self.width = width

    def area(self):
        return "Area: ",self.length * self.width
    def perimeter(self):
        return "Perimeter: ",2 * (self.length + self.width)
rectangle1 = Rectangle(5,8)
rectangle2 = Rectangle(7,10)

print(rectangle1.area())
print(rectangle1.perimeter())
print(rectangle2.area())
print(rectangle2.perimeter())

class BankAccount:
    def __init__(self,owner,balance = 0):
        self.owner = owner
        self.balance = balance
    def deposit(self,amount):
        self.balance += amount
        print("Deposited: ",amount)
        print("Current balance: ",self.balance)
    def withdrawal(self,amount):
        if (amount>self.balance):
            print ("Insuffcient balance! ")
        else:
            self.balance -= amount
            print("Withdrawed: ",amount)
            print("Owner Balance: ",self.balance)
account1 = BankAccount("Uchingnu Marma",60000)
account2 = BankAccount("Usaching Marma",8900)

print("account1")
account1.deposit(7000)
account1.withdrawal(10000000)
print("account2")
account2.deposit(40000)
account2.withdrawal(8000)
        