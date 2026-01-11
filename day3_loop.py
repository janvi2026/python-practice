for i in range (1,6):
     print(i)


for i in range(1,11):
     if i % 2 ==0:
          print(i,'even')
     else:
          print(i,'odd')


Total = 0
for i in range(1,6):
     Total +=i
print('total:', Total)




marks =[33,40,50,60,70,89,80]
count = 0
for m in marks:
     if m >= 40:
          count +=1
print("passed:", count)



salaries = [12000,45000,30000,10000]
total =0
for s in salaries:
     total +=s
print("total slary:",total)


num =[20,15,14,30,33]
count= 0
for n in num:
     if n %2 ==0:
          count += 1
print(count)


names =['sagar','janvi','sapna','sujal','sejal']
search ='janvi'
found = False
for n in names:
     if n == search:
          found = True
if found:
     print('found')
else:
     print("not found")


for i in range(4):
     for j in range(4):
          print("*" , end =" ")
     print()


for i in range(1,5):
     for j in range(i):
          print("*",end=" ")
     print()


for i in range(1,6):
     for j in range(1,i+1):
          print(j, end=" ")
     print()


for i in range(5,0,-1):
     for j in range(i):
          print("*", end=" ")
     print()


n = 5 
fact = 1
for i in range(1,n+1):
     fact *=i
print("factorial:",fact)



n = 7
is_prime = True
if n < 2:
    is_prime = False
for i in range(2, n):
    if n % i == 0:
        is_prime = False
        break
if is_prime:
    print("Prime")
else:
    print("Not Prime")



text = "Python"
rev = ""
for ch in text:
    rev = ch + rev
print(rev)



nums = [10, 45, 22, 90, 33]
max_num = nums[0]
for n in nums:
    if n > max_num:
        max_num = n
print("Max:", max_num)



i = 1
while i <=5:
     print(i)
     i +=1


n = 5
total = 0
while n > 0 :
     total += n
     n -= 1
print("total:" , total)



n = 123
rev = 0
while n >0:
     digit = n % 10
     rev = rev * 10 + digit
     n = n// 10
print(rev)


n = 4567
count = 0
while n>0:
     count += 1
     n =n//10
print(count)


i = 2
while i <=10:
     print(i)
     i += 2


n = 7
i =2
is_prime = True
while i < n :
     if n % i ==0:
          is_prime+False
          break
     i += 1
if is_prime and n > 1:
     print("prime")
else:
     print("not prime")


password = "12345"
user_input =""
while user_input != password:
     user_input= input("enter passward:")
print("login success")
