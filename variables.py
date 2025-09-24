'''def operators(): #Q1
    x=int(input('num1= '))
    y=int(input('num2= '))
    print(f'{x} + {y} = ',x+y)
    print(f'{x} / {y} = ',x/y)
    print(f'{x} ** {y} = ',x**y)
    print(f'{x} - {y} = ',x-y)
    print()
operators()

def happy_birthday(): #Q2
    name =input('you name: ')
    month= input('birth month: ')
    day = input('birth day of the month: ')
    year=input('birth year: ')
    print(name,' , your birthday is on',month,day,',',year)

def circle_area(r): #radius is the arguement Q3
    return 3.14159*r**2
def main():
    print(circle_area(7))
main()

def tri_area(b,h):
    return 0.5*b*h
print(tri_area(4,5))

def sq_area(s):
    return s**2
def rec_area(l,b):
    return l*b
def main():
    print('Square Area:',sq_area(2))
    print('Rectangle Area: ',rec_area(4,2))
main()
###########################
def calc(a,b): #Q4
    while True:
        i=int(input("1. Add 2. Subtract 3. Multiply 4. Division : "))
        if i==1:
            print(a+b)
        elif i==2:
            print(a-b)
        elif i==3:
            print(a*b)
        elif i==4:
            print(a/b)    
        w=input('Do you want to continue: y/n: ')
        if w not in 'Yy':
            break
a=int(input('Enter Number 1: '))
b=int(input('Enter Number 2: '))
calc(a,b)
import math
def cirumference(r): #radius is the arguement Q
    return math.pi*2*r
def main():
    print(cirumference(10))
main()
i=int(input('Enter a number: '))
if i >0:
    print('the number is positive')
elif i==0:
    print('the number is zero')
else:
    print('the number is negative')
###################################
i=int(input())
if i%2==0:
    print('even')
else:
    print('odd')

i=int(input('Enter age: '))
if i>=18:
    print('Eligible for voting')
else:
    print('Not Eligible')
######################################

i=int(input())
if i>100:
    print(f'Number {i} is greater than 100')
elif i==100:
    print('The Number is equal to 100. ')
else:
    print(f'Number {i} is not greater than 100')

passwd='abc123'
passwd1=input('Enter the password: ')
if passwd1==passwd:
    print('Access granted. ')
else:
    print('Not accessible')

############

a=int(input('num1: '))
b=int(input('Num2: '))
if a>b:
    print(f'{a} is greater than {b}')
elif a==b:
    print(f'{a} is equal to {b}')
else:
    print(f'{b} is greater than {a}')

age=int('Enter age: ')
if age <13:
    print('Child')
elif age>13 and age<20:
    print('Teen')
elif age>=60:
    print('Senior Citizen')
else:
    print('Adult')

#######
a=int(input('num1: '))
b=int(input('Num2: '))
c=int(input('num3: '))
if a>b and a>c:
    print(f'{a} is greatest')
elif b>a and b>c:
    print(f'{b} is the greatest')
else:
    print(f'{c} is the greatest')

t=int(input('Enter temperature: '))
if t>35:
    print('hot')
elif t>20:
    print('warm')
elif t>10:
    print('cool')
else:
    print('cold')
########
def sum_of_odds():
    a=0
    while True:
        x=int(input('Enter a Number:')) 
        if x==0:
            break
        if x%2==0:
            continue
        a+=x
    print(a)
sum_of_odds()
###########


w=1
while w<=10:
    print(w*5)
    w+=1

b=0
for a in range(1,11):
    b+=a
print('sum: ',b)

for i in range(1,6):
    print('*'*i)

def func():
    for i in range(0,10):
        print(i,end=' ')
    for e in range(6,20,2):
        print(e,end=' ')
    for e in range(5,15,2):
        print(e,end=' ')
    for e in range(10,0,-1):
        print(e,end=' ')
func()'''

def natno(n):
    for i in range(1,n+1):
        print(i)
    for i in range(50,100,2):
        print(i)
    for i in range(5,501,5):
        print(i)
    
def main ():
    
    natno(100)
main()

