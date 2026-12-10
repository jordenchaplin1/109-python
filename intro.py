print("Hello world from Python") #string
print(72) #integer (int)
print(9.99) #float
print(True) # boolean (bool)

#comment goes here

"""
This is a multi-line comment in Python.
It can span multiple lines.

"""

# Variables
name = "Jorden" #string
age =24 #integer
height = 5.9 #float
attended_class = True #boolean
PI = 3.14159 #constant (float)
ZIP_Number = 12345 #integer (int)

print(name)
print(PI)

#Concatenation (putting strings together)
print("My name is " + name + " and I am " + str(age) + " years old.") #concatenation
print(f"hello {name}, you are {age} years old.") #f-string

#Data Types with Type()
print(type(name)) #<class 'str'>
print(type(72)) #<class 'int'>
print(type(24.99)) #<class 'float'>
print(type(True)) #<class 'bool'>

print("\n") #new line

# input()
value1 = int(input("Enter the first value: ")) #input() function
value2 = int(input("Enter the second value: "))

print(value1 + value2) #addition (concatenation)

print(int(value1) + int(value2)) #addition (concatenation)

print(f"Addition value1 + value2 = {value1 + value2}" ) #addition
print(f"Subtraction value1 - value2 = {value1 - value2}")