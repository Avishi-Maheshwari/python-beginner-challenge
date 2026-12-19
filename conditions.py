#oddven condition check
num=int(input("enter the number:"))

if num%2 == 0:
            print("number is even")
else:
            print("number is odd")

#grade

marks=int(input("enter your marks(within 0-100 range):"))
if marks==100:
        print("A grade")
elif marks>=90 and marks <100:
        print("AB grade")
elif marks>=80 and marks <90:
        print("B grade")
elif marks>=70 and marks <80:
        print("BC grade")
elif marks>=60 and marks <70:
        print("C grade")
elif marks>=50 and marks <60:
        print("CD grade")
elif marks>=40 and marks <50:
        print("D grade")
elif marks>=30 and marks <40:
        print("E grade")
else :
        print("F grade")


#leap year

year=int(input("enter the year:"))

if year%400==0 or year%4==0 and year%100!=0:
        print("year is a leap year")
else:
        print("year is not a leap year")

#calculator

e=int(input("enter first number"))
f=int(input("enter second number"))

operation=input("enter the the operation to be performed")

if operation == '+':
    print("Result =", e + f)

elif operation == '*':
    print("Result =", e * f)

elif operation == '/':
    if f != 0:
        print("Result =", e / f)
    else:
        print("Division by zero is not possible")

elif operation == '-':
    print("Result =", e - f)

else:
    print("Invalid operation")

