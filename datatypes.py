
#datatypes

#int
a=10
#string
b="Avishi"
#float
c=10.5
#boolean
d=True

print(a)
print(b)
print(c)
print(d)

print(type(a))
print(type(b))
print(type(c))
print(type(d))


#temperature conversion

a=int(input("print the temperature to be converted to fahrenheit"))

b=a*(10/18)+32

print(b)

#area and perimeter of rectangle

c=int(input("enter length of rectangle"))
d=int(input("enter breadth of rectangle"))

area=c*d
peri=2*(c+d)

print(area)
print(peri)


# Comparison Operators

a = 10
b = 5

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

# Logical Operators

x = 10
y = 5

print(x > 5 and y < 10)
print(x > 15 or y < 10)
print(not(x > 5))