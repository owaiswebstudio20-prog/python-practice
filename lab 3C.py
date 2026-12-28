#QUESTIon 1

print("STUDENT BIO DATA")

dob = input("Enter Date of Birth: ")
roll_no = input("Enter Roll Number: ")
section = input("Enter Section: ")
matric_percentage = input("Enter Matric Percentage: ")
matric_grade = input("Enter Matric Grade: ")
inter_percentage = input("Enter Intermediate Percentage: ")
inter_grade = input("Enter Intermediate Grade: ")

print("\n----- STUDENT DETAILS -----")
print("Date of Birth :", dob)
print("Roll Number :", roll_no)
print("Section :", section)
print("Matric Percentage :", matric_percentage)
print("Matric Grade :", matric_grade)
print("Intermediate Percentage :", inter_percentage)
print("Intermediate Grade :", inter_grade)

#QUESTION 2

food = input("What food would you like? ")

print("Let me see if I can find you a", food.upper())

#QUESTIon 3

course1 = int(input("Enter course 1 marks: "))
course2 = int(input("Enter course 2 marks: "))
course3 = int(input("Enter course 3 marks: "))
course4 = int(input("Enter course 4 marks: "))
course5 = int(input("Enter course 5 marks: "))

total_marks = course1 + course2 + course3 + course4 + course5
average = total_marks / 5
percentage = (total_marks * 100) / 250

print("Total Marks:", total_marks)
print("Average:", average)
print("Percentage:", percentage)