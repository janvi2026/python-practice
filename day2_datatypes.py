x = 10
y = float(x)
print(y,type(y))

x = input("enter value:")
print(type(x))

x = "123"
y = int(x)
print(y,type(y))

x = [1,2,3]
y = (1,2,3)
x[0]=10
print(x)

a = 10
b = a
b = 20
print(a)

student = {"name": "ram","age": 20}
print(student["name"])

s = {1,2,3}
s.add(4)
print(s)

l =[1,2,3,4,5,6,6]
print(list(set(l)))


s = "python"
print(s[1])
print(s[4])

x = 10
print(isinstance(x,int))

data = [1,2,[3,4],(5,6)]
print(data[2][0])

x = "10"
y = int(x)
print(y, type(y))

a = 10
b = "hello"
c = 5.5
d = True
print(type(a))
print(type(b))
print(type(c))
print(type(d))


x ="10"
y = 10
print(x + x)
print(y + y)

cart = []
cart.append('egg')
cart.append('apple')
cart.append('milk')
print(cart)
cart.remove('apple')
print(cart)



marks =[45,67,89,70]
total = 0 
for m in marks:
     total += m
average = total/len(marks)
print('total;', total)
print('average:', average)


present_student = ['neha','janvi','sujal','sagar']
name ='sagar'
if name in present_student:
     print('present')
else:
     print('absent')


double_number =[1,2,3,3,4,4,5]
uniques =[]
for n in double_number:
     if n not in uniques:
          uniques.append( n)
print(uniques)


expenses = [100,56,90]
expenses.append(200)
total = sum(expenses)
print("total:", total)

marks =[ 45,56,90,80,20,95]
marks=max(marks)
print(marks)

student_name = []
student_name.append('sagar vaghela')
student_name.append('janvi vaghela')
student_name.append('janvi sagar vaghela')
student_name.append("darshan solanki")
for t in student_name:
     print('_',t)

day = ("monday","tuesday","wednesday","thursday","friday","saturday","sunday")
print(day[0])
print(day[-1]) 

student = {
     'name': 'sagar',
     'age':'27',
     'course':'electricien',
     'email':'sagarvaghela8823@gmail.com'
}
print(student['name'])
print(student['age'])
print(student['email'])


student['age']=28
print(student)

if "email" in student:
     print("email exists")
else:
     print("email not found")


marks = {
     'math':  70,
     'science': 45,
     'python': 89,
}
total = sum(marks.values())
print('total:', total)  


user ={
     'username': 'janvi',
     'password':'9328',
}
if user['username'] =='janvi' and user['password']=='9328':
     print('login success')
else:
     print('invalid login')

student = ['ravi','sagar','janvi','sapna','sujal','sagar','janvi']
unique_stud = set(student)
print(unique_stud)


classA = {'sagar','janvi','sapna','sujal'}
classB = {'sagar','janvi','pooja,''jinal'}
print(classA & classB)
