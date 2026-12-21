#exercise 1
import math
def circle_area(r):
    a = math.pi * r * r
    return a
r = float(input())
b = circle_area(r)
print(f"{b:.2f}")

#exercise 2
def max_of_three(a, b, c):
    if a > b and a > c:
        return a
    elif b > c:
        return b
    else:
        return c
a = int(input())
b = int(input())
c = int(input())
d = max_of_three(a, b, c)
print(d)

#ex 3
def cgpa_to_percent(cgpa, factor=10):
    return cgpa * factor
a = float(input())
b = input()
if b == "":
    c = cgpa_to_percent(a)
else:
    c = cgpa_to_percent(a, float(b))
print(c)

#ex 4
def count_vowels(text):
    b = 0
    for i in text:
        if i in "aeiouAEIOU":
            b += 1
    return b
a = input()
b = input()
c = input()
print(count_vowels(a))
print(count_vowels(b))
print(count_vowels(c))

#ex5
def summary(numbers):
    a = min(numbers)
    b = max(numbers)
    c = sum(numbers) / len(numbers)
    return a, b, c
numbers = [23, 45, 12, 67, 34, 89]
x, y, z = summary(numbers)
print("Minimum:", x)
print("Maximum:", y)
print("Average:", z)

#ex 6
import random
a = 0
for i in range(10):
    b = random.randint(1, 6)
    c = random.randint(1, 6)
    print(b, c)
    if b == c:
        a += 1
print("Doubles:", a)

#ex 7
a = open("todo.txt", "w")
a.write("Complete Python practice\n")
a.write("Study Data Structures\n")
a.write("Solve LeetCode problems\n")
a.close()
b = open("todo.txt", "a")
b.write("Revise previous topics\n")
b.close()
c = open("todo.txt", "r")
d = c.readlines()
for i in range(len(d)):
    print(i + 1, d[i].strip())
c.close()

#ex 8
def get_number(prompt):
    while True:
        try:
            a = float(input(prompt))
            return a
        except ValueError:
            print("Invalid input! Enter a number.")
a = get_number("Enter first number: ")
b = get_number("Enter second number: ")
c = a + b
print("Sum:", c)

#ex 9
try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    result = a / b
    print("Result:", result)
except ValueError:
    print("Error: Please enter valid numbers.")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

#ex 10
def accuracy(actual, predicted):
    correct = 0
    for i in range(len(actual)):
        if actual[i] == predicted[i]:
            correct += 1
    result = (correct / len(actual)) * 100
    return result
actual = ["rock", "paper", "scissors", "rock", "paper"]
predicted = ["rock", "paper", "rock", "rock", "scissors"]
print(accuracy(actual, predicted))