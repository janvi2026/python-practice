s = "Nurses Run"
s = s.replace(" ", "").lower()
if s == s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")


count = 0
for i in range(5):
     count += 1
print(count)


student = input('student yes/no: ')
age = int(input('age:'))
if student == 'yes' or age > 60:
     print('discount allowed')
else:
     print('no discount')


s = input("enter string: ")
if   ' j ' in s:
     print('j present')
else:
     print('a not present')
  

a = [1,2]
b = a
print(a is b )


n = 123
rev = 0
while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10
print(rev)


n = 123
total = 0
while n > 0:
    digit = n % 10
    total = total + digit
    n = n// 10
    print(total)


n = 15
if n % 2 == 0:
    print("Even")
else:
    print("Odd")

n = 200
print(n % 10)

a = 10
b = 20
if a > b:
    print(a)
else:
    print(b)


n = -5
if n > 0:
    print("positive")
elif n < 0:
    print("negative")
else:
    print("zero")


print(2 ** 3)
print(5 ** 2)

print(8/2)
print(8//2)


age = 20
if age >= 18 and age <= 35:
    print("eligible")
else:
    print("not eligible")

n = 5
if n % 5 == 0:
    print('divide to five ')
else:
    print("not divided to five")

a = 10
b = 15
c = 20
if a > b and a > c:
    print(a)
elif b > a and b > c:
    print(b)
else:
    print(c)

age = 18
if age >=18:
    print("can vote")
else:
    print("can not vote")

    
ch ='5'
if ch >='0' and ch <='9':
    print('digit')
else:
    print('not digit')

username = 'janvi'
password = '123'
if username =='janvi' and password =='123':
    print('login success')
else:
    print("invalid password")
