# Exercise 1
name="Malar Divya S"
dept="CSE"
age=18
Cgpa=8.8
print(f"I am {name} from {dept} department,age {age} , CGPa{Cgpa}")
#Exercise 2
print(type(2026))
print(type(20.3))
print(type(False))
print(type(3>2))
print(type("2026"))
#exercise 3
mark1=34
mark2=90
mark3=90
ttl=mark1+mark2+mark3
avg=ttl/3
print(f"Total marks:{ttl} and Average:{avg:.2f}")
#exer 4
c=30
f=c*9/5+32
print(f"Celsius is {c} and fahernheit is {f:.2f}")
#ex 5
length=32
breadth=54
area=length*breadth
perimeter= 2*(length+breadth)
print(f"The area of the rectangle is:{area} and perimeter is {perimeter}")
#ex 6
min=int(input())
hrs=min//60
mins=min%60
print(f"the total minutes is{min} and its calculated as {hrs} hours and {mins} minutes")
#ex 7
a,b=10,15
a,b=b,a
print(a,",",b)
#ex 8
principal=int(input())
rate=float(input())
t=int(input())
si=(principal*rate*t)/100
ttl=principal+si
print(f"Simple interst is{si} amd total amount is{ttl}")

#ex 9
att=int(input())
internal=int(input())
print(att>=75 and internal>=20)





