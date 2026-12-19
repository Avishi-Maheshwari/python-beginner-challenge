# subject list
subjects=["physics","maths","chemistry","biology","english"]

for i in range(0,len(subjects)):
  print(subjects[i])

#input of marks

marks=[]
for i in range(0,5):
    m=int(input("enter marks:"))
    marks.append(m)

total = sum(marks)
average = total / 5
highest = max(marks)
lowest = min(marks)

print("All marks:", marks)
print("Total marks:", total)
print("Average marks:", average)
print("Highest marks:", highest)
print("Lowest marks:", lowest)

#dictionary

student = {
    "name": "Avishi",
    "roll_number": 101,
    "marks": 85
}

#name search

names=["avishi","aayu","kritika","shubhangi","deshna","yashika"]
search_name=input("enter the name to be searched:")
if search_name in names:
   print("exists")
else:
   print("does not exist")

#charater count in the string
string=input("enter the string:")

frequency={}

for char in string:
     if char in frequency:
      frequency[char] = frequency[char] + 1
     else:
        frequency[char] = 1

print("Character frequency:", frequency)






    

