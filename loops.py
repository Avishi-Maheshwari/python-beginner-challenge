# 1 to 100
for i in range(1,101):
    print(i)
#table
num=int(input("enter the number"))
for i in range(1,11):
    print(num*i)

#sum
num=int(input("enter the no. of numbers of which sum is to be evaluated"))
print((num)*(num+1)/2)


# Count vowels in a word

word = input("Enter a word: ")

count = 0

for i in word:
    if i.lower() in "aeiou":
        count = count + 1

print("Total vowels =", count)


# Prime numbers between 1 and 100

for num in range(2, 101):

    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count = count + 1

    if count == 2:
        print(num)


