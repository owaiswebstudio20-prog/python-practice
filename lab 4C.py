#QUESTIN 1
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")
    
#QUESTION 2
    years = int(input("Enter years of service: "))
qualification = input("Enter qualification (Masters/Bachelors): ").strip().title()

if qualification == "Masters":
    if years >= 10:
        salary = 150000
    else:
        salary = 100000
    print("Your Salary is:", salary)

elif qualification == "Bachelors":
    if years >= 10:
        salary = 100000
    else:
        salary = 70000
    print("Your Salary is:", salary)

else:
    print("Invalid qualification!")
    
    
#QUESTIon 3
    
    age = int(input("Enter your age: "))

if age < 2:
    print("The person is a baby")
elif age < 4:
    print("The person is a toddler")
elif age < 13:
    print("The person is a kid")
elif age < 20:
    print("The person is a teenager")
elif age < 65:
    print("The person is an adult")
else:
    print("The person is an elder")