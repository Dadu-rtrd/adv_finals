print ("Student Enrollment System")

full_name = input("Enter your full name: ")
address = input("Enter your full address: ")
age = int(input("Insert your age please: "))

print ("\nAvailable Courses: ")
print ("1. BSBA")
print ("2. BSCS")
print ("3. BSAIS")

course_choice = input("Select course that you like: ")

if course_choice == "1":
    course = "BSBA"

elif course_choice == "2":
      course = "BSCS"

elif course_choice == "3":
      course = "BSAIS"

else:
     course = "Invalid Course, try it again"

num_subject = int(input("\nEnter number of subject: "))
rate_per_subject = 1500
total_pay = num_subject * rate_per_subject

print("\n = Enrollment Summary = ")
print(f" Student name: {full_name}")
print(f" Address: {address}")
print(f" Age: {age}")
print(f" Course: {course}")
print(f" No. of Subjects: {num_subject}")
print(f" Rate per Subject: {rate_per_subject}")
print(f"Your Total Payment {total_pay}")

print ("LEZOO: Feauture updated!!")
