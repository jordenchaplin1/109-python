#use the input() function to ask customer for their name and store it as a string
customer_name = input("Enter your name: ")
#Ask for the customer's age using input() and convert it into an integer using int().
customer_age = int(input("Enter your age: "))

"""
Create a function called print_receipt(name, age). This function must receive the name and age as parameters. 

Perform the calculation and display the result
Inside the function, use if/elif/else statements to calculate the price based on these rules:
Children (under 12 years old): $5.00
Adults (12 to 64 years old): $12.00
Seniors (65 years or older): $8.00
"""

#Use print() with an f-string inside the function to display a personalized receipt, including the customer's name, age, and the final price.
def print_receipt(name, age):
    if age < 12:
        price = 5.00
    elif 12 <= age < 65:
        price = 12.00
    else:
        price = 8.00
    print(f"Enter your name: {name}\nEnter your age: {age}\nHello {name}, your ticket price is: ${price:.2f}")

print_receipt(customer_name, customer_age)