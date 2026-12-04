# Student Grade Calculator

marks = int(input("Enter the Total marks:" ))
total_marks = 500
percentage = marks / total_marks * 100
print("Marks: ",marks)
print("Percentage: ",percentage)
if percentage >= 90 and percentage <= 100:
    print("Grade : A")
elif percentage >= 80 and percentage <= 90:
    print("Grade : B")
elif percentage >= 70 and percentage <= 80:
    print("Grade : C")
elif percentage >= 60 and percentage <= 70:
    print("Grade : D")
elif percentage >= 55 and percentage <= 60:
    print("Grade : E")
else:
    print("Grade : F")

# Age Eligibility Checker

age = int(input("Enter the age:"))
if age >= 18:
    print("You are allowed to drive!")
else:
    print("You are not allowed to drive!")

# Simple Calculator

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
operator = input("Enter operator (+,-,/,*): ")
if operator == "+":
    print(a + b)
elif operator == "-":
    print(a - b)
elif operator == "/":
    print(a / b)
elif operator == "*":
    print(a * b)
else:
    print("Invalid operator")

# Even / Odd checker

number = int(input("Enter the number : "))
if number % 2 == 0:
    print("Number is even!")
elif number % 2 != 0:
    print("Number is odd!")
else:
    print("Number is invalid!")

# Positive / Negative Checker

number = int(input("Enter the number : "))
if number > 0:
    print("Number is positive!")
elif number < 0:
    print("Number is negative!")
else:
    print("Number is zero!")