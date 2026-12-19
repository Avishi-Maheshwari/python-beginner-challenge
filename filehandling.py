# writing in a file
file= open("file.txt","w")

file.write("hello\n")
file.write("welcome")

file.close()

# reading a file

file=open("file.txt","r")

data=file.read()

print(data)

file.close()

#saving a student name and marks in the file

name=input("write the name of student:")
marks=input("write marks of student:")

file=open("student.txt","w")
file.write("name of the student" + name + "\n")
file.write("marks of student" + name + "\n")

file.close()

file=open("student.txt","r")

data=file.read()

print(data)

file.close()

# Exercise 3: Handle Invalid Numeric Input

try:
    num = int(input("Enter a number: "))
    print("You entered:", num)

except ValueError:
    print("Invalid input! Please enter a valid number.")

#Exercise 4:handle missing or empty file

try:
    file=open("student.txt","r")
    data=file.read()

    if data.strip():
        print("student details:")
        print(data)
    else:
        print("file is empty")

except FileNotFoundError:
     print("file not found.pls create the file first")
     






