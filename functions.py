#largest of the 3
def largest(a,b,c):
    if(a>b and a>c):
        print(a)
    elif(b>c):
        print(b)
    else:
        print(c)

a=int(input("enter first number"))
b=int(input("enter second number"))
c=int(input("enter third number"))

largest(a,b,c)

#prime

count=0

def prime(a):
    count=0

    for i in range(1, a + 1):
            if a % i == 0:
                count = count + 1

    if count>2 :
     print("no. is not prime")
    else:
     print("no. is prime")

a=int(input("enter the number"))
prime(a)

#average
def average_marks(marks):
    total = sum(marks)
    average = total / len(marks)
    return average

# Taking marks as input
marks = []

for i in range(5):
    m = int(input("Enter marks: "))
    marks.append(m)

result = average_marks(marks)

print("Average marks =", result)

#operators function


# Calculator using Functions

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Division by zero is not possible"


# Taking input
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

operation = input("Enter operation (+, -, *, /): ")

# Calling functions
if operation == '+':
    print("Result =", add(a, b))

elif operation == '-':
    print("Result =", subtract(a, b))

elif operation == '*':
    print("Result =", multiply(a, b))

elif operation == '/':
    print("Result =", divide(a, b))

else:
    print("Invalid operation")




