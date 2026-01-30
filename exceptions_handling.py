try:
     a = int(input("enter a number"))
     b = int(input("enter a another number"))
     print(a/b)
except:
     print("Error: you cannot divide by zero or enter invalid input")

try:
     x = int(input("enter number:"))
     y = int(input("enter number:"))
     print(x/y)
except ZeroDivisionError:
     print("you entered zero")
except ValueError:
     print("please enter only number")

try:
     x = int(input("enter first number"))
     y = int(input("enter second number"))
except ZeroDivisionError:
     print("can not divide by zero")
else:
     print("calculat succesfully")

try :
     f = open("data.txt",'r')
     print(f.read())
except:
     print("file not found")
finally:
     print("programm finished")