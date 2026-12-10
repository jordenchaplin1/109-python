#Create
student = {
    "first_name": "Bruce",
    "last_name": "Wayne",
    "age": 28
}

#Read (Access)
print(student["first_name"]) #Bruce
print(student["last_name"]) #Wayne
print(student["age"]) #28
# print(student["major"]) #KeyError: 'major' (key does not exist)

print(student.get("first_name")) #Bruce
last_name_value = student.get("last_name") #Wayne
print(last_name_value) #Wayne

print(student.get("major", "Undeclared")) #Undeclared (key does not exist)

#Adding new Item (key:value)
student["graduation_year"] = 2023
print(student) #2023
print(student["graduation_year"])