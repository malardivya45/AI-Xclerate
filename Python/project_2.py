#exercise 1
nu=int(input())
if nu%2==0:
    print("Even")
else:
    print("Odd")

#exercise 2
a=int(input())
b=int(input())
c=int(input())
if a>b and a>c:
    print(a,"is greatest of 3")
elif b>a and b>c:
    print(b,"is greater number")
else:
    print(c,"is greater number")

#excercise 3
units = int(input())
if units <= 100:
    bill = 0
elif units <= 200:
    bill = (units - 100) * 2.25
else:
    bill = (100 * 2.25) + (units - 200) * 4.50
print(f"Electricity bill: Rs. {bill:.2f}")

#exercise 4
year = int(input("Enter year: "))
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Leap year")
else:
    print("Not a leap year")

#exercise 5
n=int(input())
sum=0
for i in range(1,n):
    sum+=i
print("Sum :",sum)

#exercise 6
c=0
for i in range(1,50):
    if i%5==0 and i%3==0:
        print(i,end=" ")
        c+=1
print("Total numbers are:",c)

#exercise 7
num=int(input())
mul=1
for i in range(1,num):
    mul*=i
print("FActorial:",mul)

#exercise 8
d=int(input())
co=0
while rem>0:
    rem=d%10
    co+=1
    d/=10
print("number of digits are:",co)

#exercise 9
pyra=int(inout())
for i in range(1,pyra+1):
    for j in range(1,j+1):
        print(j,end=" ")
    print()

#exercise 10
prime=int(input())
for i in range(2, prime):
    if prime % i == 0:
        print("Not Prime")
        break
else:
    print("Prime")

