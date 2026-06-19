#Write a program to display your name, college name, and favorite programming language using print(). 
print("Name: Sakshi")
print("College Name: zeal collage")
print("Favorite Programming Language: Python")

#Take user input for name and age, then display: "Hello Sham, you are 22 years old." 
name = input("Enter your name: ")
age = input("Enter your age: ")
print(f"Hello {name}, you are {age} years old.")

#Create variables for: ● Student name ● Roll number ● Percentage ● Passed status Print all values in a 
#formatted way. 
student_name = "Sham"
roll_number = 101
percentage = 85.5
passed_status = True

print("Student Details")
print("----------------")
print(f"Student Name : {student_name}")
print(f"Roll Number  : {roll_number}")
print(f"Percentage   : {percentage}%")
print(f"Passed       : {passed_status}")

#dentify which of the following variable  names are invalid and rewrite them correctly: ● 1name
#  ● student-name ● class ● total marks ● user_name 
#| Invalid Variable Name | Reason                  | Correct Variable Name           |
#| --------------------- | ----------------------- | ------------------------------- |
#| `1name`               | Starts with a number    | `name1` or `student_name`       |
#| `student-name`        | Contains a hyphen (`-`) | `student_name`                  |
#| `class`               | Reserved keyword        | `class_name` or `student_class` |
#| `total marks`         | Contains a space        | `total_marks`                   |
#| `user_name`           | Valid variable name     | `user_name`                     |

# Create variables of type: ● int ● float ● str ● bool Print each variable with its data type using 
# type()
age = 22              
percentage = 85.5     
name = "Sham"         
passed = True        

print("Age:", age, "| Data Type:", type(age))
print("Percentage:", percentage, "| Data Type:", type(percentage))
print("Name:", name, "| Data Type:", type(name))
print("Passed:", passed, "| Data Type:", type(passed))

#Take two numbers as input from the user and display their sum. 
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number:"))
sum = num1 + num2
print("Sum =", sum)

#Take a decimal number as input and convert it into: ● integer ● string Display all converted values. 
decimal_num = float(input("Enter a decimal number: "))

integer_num = int(decimal_num)
string_num = str(decimal_num)

print("Original Decimal:", decimal_num)
print("Integer Value:", integer_num)
print("String Value:", string_num)

#Take user input for age and check whether the input type is string or integer.
age = input("Enter your age: ")

print("Age:", age)
print("Data Type:", type(age))

#Write a program to perform: ● Addition ● Subtraction ● Multiplication ● Division ● Modulus on two 
# user-input numbers.
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2
modulus = num1 % num2

print("\nResults:")
print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
print("Division:", division)
print("Modulus:", modulus)

# Take two numbers as input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print("\nComparison Results:")
print("Greater than:", num1 > num2)
print("Less than:", num1 < num2)
print("Equal to:", num1 == num2)
print("Not equal to:", num1 != num2)

#Create a login system using logical operators: ● Username must be "admin" ● Password must be
#  "1234" Display login success or failure.
# Login System using logical operators

username = input("Enter username: ")
password = input("Enter password: ")

# Check credentials using logical operator
if username == "admin" and password == "1234":
    print("Login Successful ✅")
else:
    print("Login Failed ❌")

#Write a program to check whether a number is: ● Positive ● Negative ● Zero
num = float(input("Enter a number: "))


if num > 0:
    print("The number is Positive")
elif num < 0:
    print("The number is Negative")
else:
    print("The number is Zero")

#Take marks as input and print grade: ● A → 90 and above ● B → 75 to 89 ● C → 50 to 74 ● Fail → below 50
marks = float(input("Enter marks: "))

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
else:
    print("Fail")

# Write a program to check whether a number is even or odd. 
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("The number is Even")
else:
    print("The number is Odd")

#Take age as input and determine: ● Child ● Teenager ● Adult ● Senior Citizen 
age = int(input("Enter your age: "))
if age < 13:
    print("Child")
elif age < 20:
    print("Teenager")
elif age < 60:
    print("Adult")
else:
    print("Senior Citizen")

#Create a simple calculator using if-elif-else. Operations: ● Addition ● Subtraction ● Multiplication 
# ● Division 
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\nChoose an operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice (1-4): "))

if choice == 1:
    print("Result =", num1 + num2)
elif choice == 2:
    print("Result =", num1 - num2)
elif choice == 3:
    print("Result =", num1 * num2)
elif choice == 4:
    if num2 != 0:
        print("Result =", num1 / num2)
    else:
        print("Division by zero is not allowed.")
else:
    print("Invalid choice!")

# Print numbers from 1 to 20 using a for loop. 
for i in range(1, 21):
    print(i)

#Print all even numbers between 1 and 50. 
for i in range(1, 51):
    if i % 2 == 0:
        print(i)

#Print the multiplication table of a user-input number. 
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

#Use a while loop to print numbers from 10 to 1. 
num = 10

while num >= 1:
    print(num)
    num -= 1

#Write a program to calculate the sum of numbers from 1 to 100. 
total = 0

for i in range(1, 101):
    total += i

print("Sum of numbers from 1 to 100 =", total)

#Take a number from the user and count how many digits it contains. 
num = int(input("Enter a number: "))
count = 0
num = abs(num)
if num == 0:
    count = 1
else:
    while num > 0:
        num = num // 10
        count += 1

print("Number of digits =", count)

#Print numbers from 1 to 20, but stop the loop when the number becomes 15. 
for i in range(1, 21):
    if i == 15:
        break
    print(i)

#Print numbers from 1 to 20, skipping all multiples of 3. 
for i in range(1, 21):
    if i % 3 == 0:
        continue
    print(i)

#Create a password checking system that keeps asking until the correct password is entered. 
correct_password = "1234"
while True:
    password = input("Enter password: ")
    if password == correct_password:
        print("Login Successful!")
        break
    else:
        print("Wrong password. Try again.")

#Print the following pattern: * ** *** **** ***** 
for i in range(1, 6):
    print("*" * i)

#Print a multiplication table from 1 to 5 using nested loops. 

for i in range(1, 6):          
    print(f"\nTable of {i}")
    for j in range(1, 11):      
        print(f"{i} x {j} = {i * j}")

#Create a number square pattern: 1111 2222 3333 4444 

for i in range(1, 5):
    for j in range(1, 5):
        print(i, end="")
    print()

#Create a list of 5 student names and print: ● First student ● Last student ● Total number of students 
students = ["Amit", "Neha", "Rahul", "Pooja", "Sakshi"]
print("First student:", students[0])
print("Last student:", students[-1])
print("Total number of students:", len(students))

#Take 5 numbers from the user and store them in a list. 
numbers = []

for i in range(5):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

print("List of numbers:", numbers)

#Perform the following operations on a list: ● append() ● remove() ● pop() ● sort()
numbers = [10, 5, 20, 15]

print("Original list:", numbers)

numbers.append(30)
print("After append(30):", numbers)

numbers.remove(5)
print("After remove(5):", numbers)

removed_item = numbers.pop()
print("After pop():", numbers)
print("Popped item:", removed_item)

numbers.sort()
print("After sort():", numbers)

#Print all elements of a list using a loop. 
numbers = [10, 20, 30, 40, 50]

for item in numbers:
    print(item)

#Find: ● Maximum value ● Minimum value ● Sum of all elements from a number list. 
numbers = []

for i in range(5):
    num = int(input("Enter a number: "))
    numbers.append(num)

print("Maximum value:", max(numbers))
print("Minimum value:", min(numbers))
print("total of all elements:", total(numbers))

#Create a list of 10 numbers and print: ● First 5 elements ● Last 3 elements ● Alternate elements using 
# slicing 
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("First 5 elements:", numbers[:5])

print("Last 3 elements:", numbers[-3:])

print("Alternate elements:", numbers[::2])

#Create a tuple containing: ● Name ● Age ● City Print all values separately. 
person = ("Sakshi", 20, "Pandharpur")

print("Name:", person[0])
print("Age:", person[1])
print("City:", person[2])

#Try changing a tuple value and observe what happens. 
person = ("Sakshi", 20, "Pandharpur")

print("Original tuple:", person)
person[1] = 25

#Create a tuple with 5 numbers and find: ● Maximum value ● Minimum value ● Total sum 
numbers = (12, 45, 7, 30, 18)

print("Maximum value:", max(numbers))

print("Minimum value:", min(numbers))

print("Total sum:", sum(numbers))

#Perform tuple packing and unpacking using student details
student = ("Sakshi", 20, "Pandharpur")

print("Packed Tuple:", student)

name, age, city = student

print("\nUnpacked Values:")
print("Name:", name)
print("Age:", age)
print("City:", city)

#Create a mini ATM menu: ● Check balance ● Deposit ● Withdraw ● Exit Use loops and conditional 
# statements. 
balance = 1000

while True:
    print("\n===== MINI ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = int(input("Enter your choice (1-4): "))

    if choice == 1:
        print("Your scurrent balance is:", balance)

    elif choice == 2:
        amount = int(input("Enter deposit amount: "))
        balance += amount
        print("Amount deposited successfully!")
        print("Updated balance:", balance)

    elif choice == 3:
        amount = int(input("Enter withdrawal amount: "))
        if amount <= balance:
            balance -= amount
            print("Please collect your cash.")
            print("Remaining balance:", balance)
        else:
            print("Insufficient balance!")

    elif choice == 4:
        print("Thank you for using ATM. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1-4.")

#Create a student result management program using lists and conditions. Requirements: 
# ● Store student marks ● Calculate average ● Display grade ● Show highest marks 
marks = []

for i in range(5):
    mark = int(input(f"Enter marks of student {i+1}: "))
    marks.append(mark)

total = sum(marks)
average = total / len(marks)

highest = max(marks)

print("\n===== RESULT SUMMARY =====")
print("Marks:", marks)
print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", highest)

if average >= 75:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 40:
    grade = "C"
else:
    grade = "Fail"

print("Grade:", grade)