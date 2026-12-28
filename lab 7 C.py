"""
def favorite_book(title):   						# Defined the function and took the title parameter
    print("One of my favorite books is " + title)	# Printed the book name

favorite_book("Alice in Wonderland")				# Called the function and passed the book title

#Question 1 solved

def max(a, b, c):                   # Function to receive three numbers
    if a >= b and a >= c:           # Will check if a is the largest
        return a                    # Will return a
    elif b >= a and b >= c:         # Will check if b is the largest
        return b                    # Will return b
    else:                           # If a and b are not the maximum
        return c                    # Will return c
        
#Question 2 solved

result = max(17, 28, -15)            # Called the function and passed three numbers
print("Maximum number is:", result) # Displayed the maximum number

def find_gcd(a, b):                 # Function to find the GCD
    while b != 0:                   # Loop will run until b is not zero
        a, b = b, a % b             # Values will update using the remainder
    return a                        # Will return the final GCD

num1 = 28                           # Stored the first number
num2 = 60                           # Stored the second number

result = find_gcd(num1, num2)       # Called the GCD function
print("GCD is:", result)            # Displayed the GCD result

#Question 3 solved
"""



# Defined the function with default country
def describe_city(city, country="Qatar"):
    # Displayed the city and country
    print(city + " is in " + country + ".")

describe_city("Doha")								# Default country Qatar will be used
describe_city("Mesaieed")							# Default country Qatar will be used
describe_city("Dubai", "UAE")						# Passed a different country argument













