def is_even(n):
     return n % 2==0
print(is_even(10))
print(is_even(7))



def salary_calculat(salary,bouns):
     return salary + bouns
print(salary_calculat(30000,50000))


def revers_number(n):
     rev = 0
     while n > 0 :
          rev = rev * 10 + n % 10
          n //=10
     return rev
print(revers_number(123))


def count_digit(n):
     count = 0
     while n > 0:
          count += 1
          n //= 10
     return count
print(count_digit(456789))


def is_present(name,student):
     return name is student


def login (username,passward):
     if username =='janvi' and passward =='1234':
          return True
     return False
print(login('janvi','1234'))
