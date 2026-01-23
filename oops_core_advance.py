class student :
     def __init__(self,name,roll,course):
          self.name = name 
          self.roll = roll
          self.course = course

     def show (self):
          print(student_info.name)
          print(student_info.roll)
          print(student_info.course)
student_info =student("niha",'23','python')
student_info.show()



class car:
     def __init__(self,model,price):
          self.model = model
          self.price = price
my_car = car('kia','500000')
print(my_car.model)
print(my_car.price)
          

class student:
     def __init__(self,name,marks):
          self.name =name
          self.marks = marks
s1 = student('hiral','40')
print(s1.name,s1.marks)
          



class Student:
    def __init__(self, name, marks):   # Constructor bana
        self.name = name
        self.marks = marks

    def show(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

# Object creation
s1 = Student("Hiral", 90)
s1.show()


class Demo:
     count = 0

     def __init__(self):
          Demo.count+=1
     
     @classmethod
     def get_count(cls):
          return cls.count
d1 = Demo()
d3 = Demo()
print(Demo.get_count())


class Demo:
     @staticmethod
     def greet():
          print('hello')
Demo.greet()
# d = Demo
# d.greet()


class Bank:
     def __init__(self):
          self.__balance = 0
     def deposit(self,amt):
          self.__balance += amt
     
     def get_balance(self):
          return self.__balance
b = Bank()
b.deposit(1000)
b.deposit(500)
print(b.get_balance())


class Animal:
     def speak(self):
          print("Animal speak")
class Dog (Animal):
     def speak(self):
          print("dog bhorks")
d = Dog()
d.speak()


class Bird():
     def fly(self):
          print("Bird flies")
class Airplane():
     def fly(self):
          print("Ariplane flies")
for obj  in (Bird(),(Airplane())):
     obj.fly()




from abc import ABC,abstractmethod

class Shape(ABC):
     @abstractmethod
     def area(self):
          pass
class Squars(Shape):
     def area(self):
          return 4 * 4
s1 =Squars()
print(s1.area())



class test:
     def __init__(self):
          print("object created")
     def __del__(self):
          print("object destroyed")
t = test()
del t 


class parent:
     def show(self):
          print("parent")
class child(parent):
     def show(self):
          print("child")
p = parent()
p.show()
c= child()
c.show()


class point:
     def __init__(self,x):
          self.x =x
     def __add__(self,other):
          return self.x + other.x
p1 = point(10)     
p2 = point(15)
result = p1 + p2
print(result)
