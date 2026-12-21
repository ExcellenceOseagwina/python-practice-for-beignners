# FUNCTIONS
# COURSE GUIDE: The runnable examples below demonstrate the main ideas.
# Comments explain what each part does. Later challenge prompts and sample
# solutions are kept as comments so they do not all run at once. Read a
# challenge, copy just its solution into a separate file, and run that copy.
# Keep this lesson as your reference while you try the challenges yourself.
#
# LEARNING PATH
# Work through the lessons and challenges in order. Each stage uses ideas from
# the previous one and gradually combines them in larger programs.
# 1. Define and call functions (Lesson 1; Challenges 1-3).
# 2. Pass information with parameters and arguments (Lesson 2; Challenges 4-7).
# 3. Return values for other code to use (Lesson 3; Challenges 8-14).
# 4. Use defaults and keyword arguments (Lesson 4; Challenges 15-17).
# 5. Combine functions with conditions and loops in FizzBuzz (Lesson 5).
# 6. Accept flexible inputs with *args and **kwargs (Lesson 6).
# 7. Understand local and global scope (Lesson 7).
# 8. Split a larger task into focused functions (Lesson 8).
# 9. Combine functions by calling one function from another.
# 10. Practise the ideas together in the larger challenges that follow.
#
# HOW TO STUDY EACH EXAMPLE
# First read the task and predict what the example should do. Next, trace the
# example line by line, paying attention to indentation. Then run your copied
# version and compare its result with the expected output. Change one argument
# or input and explain the difference. Finally, try a similar challenge alone.
#
# KEY WORDS TO REMEMBER
# A definition (the code starting with def) describes a function. A call runs
# it. Parameters are names in the definition; arguments are values in a call.
# print() shows information to a person. return gives a value back to Python
# code so it can be stored, displayed, or used in another calculation.

# ======== RUNNABLE EXAMPLES ========

# A function definition stores instructions under a name. The indented line
# belongs to the function body, and the function runs when it is called.
def greet():
    print("Hello, Python learner!")


greet()

# A parameter is a name in a function definition. An argument is the value
# passed to that parameter when the function is called.
def introduce(name):
    print(f"My name is {name}.")


introduce("Amina")
introduce("David")

# return sends a result back to the caller. Saving that result lets us use it
# later; print() by itself only displays a value.
def add_numbers(first_number, second_number):
    return first_number + second_number


sum_of_numbers = add_numbers(12, 8)
print(f"The sum is {sum_of_numbers}.")

# The remainder operator (%) tells us what is left after division. A number
# with a remainder of 0 when divided by 2 is even; all other whole numbers are
# odd. The returned words can be printed by the caller.
def describe_evenness(number):
    if number % 2 == 0:
        return "even"
    return "odd"


print(f"7 is {describe_evenness(7)}.")

# A function can make a decision using its parameter. The combined condition
# comes first because a number divisible by both 3 and 7 also passes each
# individual divisibility check.
def fizzbuzz(number):
    if number % 3 == 0 and number % 7 == 0:
        return "FizzBuzz"
    # Check the combined case first; otherwise a multiple of both would match
    # the 3-only branch and never reach the 7-only branch.
    if number % 3 == 0:
        return "Fizz"
    if number % 7 == 0:
        return "Buzz"
    return str(number)


# Call the same function for several values. range(1, 16) includes 1 through
# 15 because range() stops before its second argument.
for number in range(1, 16):
    print(fizzbuzz(number))

# A default argument is used when the caller leaves that parameter out.
# Keyword arguments name the parameter, so their order in the call can vary.
def welcome(name="learner", course="Python"):
    return f"Welcome, {name}! You are learning {course}."


print(welcome())
print(welcome(course="functions", name="Amina"))

# *args gathers extra positional arguments into a tuple. This lets one
# function add different numbers of values without changing its definition.
def calculate_total(*prices):
    return sum(prices)


print(f"Total price: {calculate_total(10, 15, 5)}")

# **kwargs gathers extra named arguments into a dictionary. .items() gives
# each key and value so the function can display every detail.
def show_details(**details):
    for label, value in details.items():
        print(f"{label}: {value}")


show_details(name="Amina", country="Nigeria")

# Variables created inside a function are local to that function. The outer
# score keeps its value after report_score() finishes.
score = 72


def report_score():
    score = 95
    print(f"Score inside the function: {score}")


report_score()
print(f"Score outside the function: {score}")

# A function can also update a global name with the global keyword. This is
# included to demonstrate scope; for most programs, returning a new value is
# easier to follow than changing shared state.
lesson_count = 0


def complete_lesson():
    global lesson_count
    lesson_count += 1


complete_lesson()
complete_lesson()
print(f"Completed lessons: {lesson_count}")

# Functions can be combined: calculate_average() reuses calculate_total()
# and returns the result so the caller can decide how to display it. The *
# in the call unpacks the scores tuple into separate arguments; provide at
# least one score so the average does not divide by zero.
def calculate_average(*scores):
    total = calculate_total(*scores)
    return total / len(scores)


average_score = calculate_average(80, 90, 100)
print(f"Average score: {average_score}")

# ======== LESSON 1: Defining and calling a function ========
# GOAL: Recognize that defining a function does not run its body. The function
# runs only when its name is called. Indentation marks the instructions that
# belong to the function. Use a colon after the definition line.
# def starts a function definition. The indented print line is its body.
# Defining a function saves the steps; calling greet() runs those steps.
# def greet():
#     print("Hello World!")

# Calling greet() runs the function. Each call prints the greeting again.
# greet()
# print("New Session")
# greet()
# print("Another Session")

# ======== LESSON 2: Parameters and arguments ========
# GOAL: Make one function useful for different values. A parameter is a local
# name that receives the argument given in a call. Positional arguments match
# parameters from left to right, so their order matters.
# The name inside the parentheses is a parameter. It receives a value each
# time the function is called. Here, even is the number the function checks.
# def is_even(even):
#     # % gives the remainder. Even numbers have no remainder after division by 2.
#     if even % 2 == 0:
#         print(f"{even} is even")
#     else:
#         print(f"{even} is odd")

# These loops call is_even() with many different numbers. Each supplied number
# is an argument, and it becomes the value of the even parameter for that call.
# for i in range(1, 10):
#     is_even(i)
# for i in range(100, 250):
#     is_even(i)

# CHALLENGE 1: Make a greeting function
# Define a function that prints a greeting, then call it to see the result.
# Create a function that needs to greet someone.

# def greet():
#       print("Hello, Excellence!")
# greet()

# CHALLENGE 2: Make a goodbye function
# A function can contain any instructions. Call this one twice to print goodbye
# two times.
# Create a function that say's goodbye.

# def say_goodbye():
#     print("Goodbye!")
# say_goodbye()
# say_goodbye()

# CHALLENGE 3: Introduce yourself twice
# Put both print instructions in the function body. Calling the function twice
# repeats both lines.
# Write a Python program that lets to introduce yourself, not just once, but twice.

# What your program should do
# Define a function called introduce.
# Inside the function, print these two lines, one after the other:
# My name is Python Robot.
# I am learning functions!
# Call the function two times so the introduction appears twice.

# Output

# My name is Python Robot.
# I am learning functions!
# My name is Python Robot.
# I am learning functions!

# def introduce():
#     print("My name is Python Excellence")
#     print("I am learning functions!")

# introduce()
# introduce()
# introduce()

# GUIDED PRACTICE: parameters and arguments
# Do these challenges in order: begin with one parameter, call the function
# with different arguments, then add more parameters. Keep the meaning of each
# argument clear by matching it to the corresponding parameter.
# Parameters are the names in a function definition. Arguments are the actual
# values supplied when calling that function.
# CHALLENGE 4: Greet a person by name
# Use a name parameter so the function can greet different people.

# Your task:
# Create a Python function named greet that:
# 1. Accepts one parameter called name.
# 2. Prints Hello, followed by the person's name.
# 3. Call the function with the any argument.
# Expected output:
# Hello, Excellence

# def greet(name):
#     print("Hello,", name)

# greet("Excellence")

# CHALLENGE 5: Try different names
# Call the same function with a different argument each time. The function code
# stays the same, while the name in the message changes.
# Create a function named introduce that:
# 1. Accepts one parameter called name.
# 2. Prints My name is followed by the person's name.
# 3. Call the function three times using these arguments:
#    - "Excellence"
#    - "David"
#    - "Sarah"

# Output:
# My name is Excellence
# My name is David
# My name is Sarah

# def intro(name):
#     print("My name is", name)

# intro("Excellence")
# intro("David")
# intro("Sarah")

# CHALLENGE 6: Welcome students
# The student_name parameter receives each name supplied by the calls below.

# Create a function named student_info that:
# 1. Accepts one parameter called student.
# 2. Prints Welcome to Python, followed by the student's name.
# 3. Calls the function twice using these arguments:
#    - "Excellence"
#    - "Michael"
# Expected output:
# Welcome to Python, Excellence
# Welcome to Python, Michael

# def student_info(student_name):
#     print("Welcome to Python,", student_name)

# student_info("Excellence")
# student_info("Michael")

# CHALLENGE 7: Use more than one parameter
# A function can have several parameters. Give one matching argument for each
# parameter when you call it, in the same order.
# Create a Python function named student_info that accepts three parameters:
# 1. name
# 2. age
# 3. course
# Inside the function, use print() to display:
# - The student's name.
# - The student's age.
# - The student's course.

# Then call the function with these arguments:
# - Name: "Excellence"
# - Age: 100
# - Course: "Cyber Security"

# Output
# Your program should produce:
# Student Name: Excellence
# Student Age: 100
# Student Course: Cyber Security

# def student_info(name, age, course):
#     print(f'''
# Student Name: {name}
# Student Age: {age}
# Student Course: {course}
#           ''')
# student_info("Excellence", 100, "Cyber Security")

# ======== LESSON 3: Returning a value ========
# GOAL: Separate calculation from display. A returned value can be saved in a
# variable or passed to another function. A printed value is only displayed;
# it does not automatically become an answer the rest of the program can use.
# return sends a value back to the place that called the function. The caller
# can save that value in a variable or use it in another calculation.
# def function_name():
#     return 100

# This call gets 100 back, then stores it in number.
# number = function_name()

# Challenge 8: Add a sequence of numbers
# This function should add every whole number from 1 through n. The loop uses
# n + 1 because range() stops before its ending value.
# Write a function called sigma
# Create sigma(n) to add the whole numbers from 1 through n and return the
# total. For example, sigma(5) should return 15 (1 + 2 + 3 + 4 + 5).

# int() changes the text from input() into a whole number for the function.
# get_number = int(input("Enter number: "))

# n is the parameter: it receives the last number to add. total keeps the
# running sum, and return sends the finished sum back to the caller.
# def sigma(n):
#     total = 0
#     for i in range(1, n + 1):
#         total+=i
#     return total # print(total)  ----> since you are getting input from user

# Call the function with the number entered above. Use print() to show the
# returned answer on the screen.
# print(sigma(get_number))

# because: 1 + 2 + 3 + 4 + 5 = 15

# CHALLENGE 9:
# Write a Python function called track_volunteer_hours that calculates the total number of volunteer hours after a health campaign.

# The function should accept two parameters:
# - initial_hours: An integer representing the volunteer's previously recorded hours.
# - additional_hours: An integer representing the new hours contributed during the health campaign.
# Add the additional hours to the initial hours and return the updated total.

# initial_hours_data = int(input("Enter Number: "))
# additional_hours_data = int(input("Enter Number: "))

# def track_volunteer_hours(initial_hours, additional_hours):
#
#     total = initial_hours + additional_hours
#     return total   # print(total)
# track_volunteer_hours(initial_hours_data, additional_hours_data)

# CHALLENGE 10:
# Create a Python function named generate_login_string that accepts two parameters: username and day_of_week.

# The function should combine the employee's username and the current day of the week to generate a login string.

# Requirements:
# 1. The function must be named generate_login_string.
# 2. It must accept two parameters:
#    - username (string): The employee's username.
#    - day_of_week (string): The current day of the week (e.g., "Monday").

# get_username = str(input("Enter Username: "))
# get_day_of_week = str(input("Enter day of the week: "))

# def generate_login_string(username, day_of_week):
#
#     login = username + " " + day_of_week
#     return login # print(login)

# generate_login_string(get_username, get_day_of_week)

# CHALLENGE 11:
# You are given two numbers, num1 and num2, as input.

# Your task is to multiply these two numbers, calculate their product, and store the result in a variable named product.

# What value should be stored in product after multiplying num1 by num2?

# num1 = int(input())
# num2 = int(input())
# product = 0

# def get_product(product_one, product_two):
#     product = product_one * product_two
#     print("product =", product)
# get_product(num1, num2)

# Challenge 12 — Greeting Function

# Objective: Create a function that returns a person's name as a greeting.
# Instructions
# Write a Python function called greet that:
# 1. Accepts one parameter called name.
# 2. Uses return to send back the greeting "Hello, " followed by the person's name.
# 3. Calls the function with the argument "Excellence".
# 4. Stores the returned value in a variable called message.
# 5. Uses print() to display the value stored in message.

# def greet(name):
#     return "Hello, " + name

# message = greet("Excellence")
# print(message)

# Challenge 13 — Calculator Function

# Objective: Create a function that accepts two numbers, adds them together, and returns the result.
# Instructions
# Write a Python function called add_numbers that:
# 1. Accepts two parameters: a and b.
# 2. Uses return to send back the sum of both parameters.
# 3. Calls the function with the arguments 15 and 25.
# 4. Stores the returned value in a variable called result.
# 5. Displays the result using print().

# Output
# 40

# def add_numbers(a, b):
#     return a + b
# total = add_numbers(15, 25)
# print(total)

# Challenge 14 — Product Information Calculator

# Objective: Create a function that calculates the total cost of purchasing multiple units of a product and returns the calculated value.
# Instructions
# Write a Python function called calculate_total that:
# 1. Accepts two parameters: price and quantity.
# 2. Uses return to calculate and send back the total cost (price × quantity).
# 3. Calls the function with:
#    - price = 2500
#    - quantity = 4
# 4. Stores the returned value in a variable called total_cost.
# 5. Displays the result using print().

# Output
# 10000

# def calculate_total(price, quantity):
#     return price * quantity

# total_cost = calculate_total(2500, 4)
# print(total_cost)

# ======== LESSON 4: Default parameters and keyword arguments ========
# GOAL: Let a caller leave out an optional value or name a value explicitly.
# Required parameters must come before parameters with defaults. A default is
# used only when the caller does not supply that argument.
# Challenge 15 — Default Greeting Function

# Objective
# Create a Python function named greet() that uses a default parameter.
# Requirements
# 1. Define a function named greet.
# 2. Give it one parameter named name.
# 3. Set the default value of name to "Excellence".
# 4. Inside the function, print a greeting using the person's name.
# 5. Call the function twice:
#    - First, without providing an argument.
#    - Second, providing "David" as the argument.
# Expected output
# Hello, Excellence!
# Hello, David!

# def greet(name="Excellence"):
#     return 'Hello, ' + name + "!"
# print(greet())
# print(greet("David"))

# Challenge 16: Student Information Function

# Objective
# Create a function named student_info() that uses multiple default parameters.
# Requirements
# 1. Define a function named student_info.
# 2. Give it three parameters:
#    - name with default value "Excellence".
#    - age with default value 28.
#    - country with default value "Nigeria".
# 3. The function must return a sentence containing the student's name, age, and country.
# 4. Call the function three times:
#    - Without providing any arguments.
#    - Providing only "David" as the argument.
#    - Providing "Michael", 25, and "Ghana" as arguments.
# Output
# My name is Excellence, I am 28 years old, and I live in Nigeria.
# My name is David, I am 28 years old, and I live in Nigeria.
# My name is Michael, I am 25 years old, and I live in Ghana.

# def student_info(name="Excellence", age=28, country="Nigeria"):
#     return f"My name is {name}, I am {age} years old, and I live in {country}."

# print(student_info())
# print(student_info(name="David"))
# print(student_info(name="Michael", age=25, country="Ghana"))

# Challenge 17: Product Price Calculator

# Objective
# Build a product price calculator using multiple default parameters.
# Requirements
# Create a function named calculate_price() with these parameters:
# Parameter	Default value
# price	Required — no default
# quantity	1
# discount	0

# Your function must:
# 1. Multiply price by quantity.
# 2. Subtract discount from the total.
# 3. Return the final price.
# 4. Call the function three times:
#    - calculate_price(5000)
#    - calculate_price(5000, 3)
#    - calculate_price(5000, 3, 2000)

# Output
# 5000
# 15000
# 13000

# This example demonstrates default parameter values. `price` is required;
# if omitted, Python reports an error. `quantity` and `discount` are optional
# because they have defaults. The example is commented like the others, so
# copy and uncomment it in a scratch file before running it.
# def calculate_price(price, quantity=1, discount=0):
#     # Multiply the price of one item by the number of items bought.
#     total = price * quantity
#     # Reduce the amount due by the discount, which is a fixed amount here.
#     total -= discount
#     # return sends the answer back to the caller; it does not display it.
#     return total
# These calls use the default values, then override quantity, then override
# both optional values. print() displays each returned answer.
# def calculate_price(price, quantity=1, discount=0):
#     # Multiply the price of one item by the number of items bought.
#     total = price * quantity
#     # Subtract the fixed discount, then return the amount due.
#     total -= discount
#     return total


# print(calculate_price(5000))
# print(calculate_price(5000, 3))
# print(calculate_price(5000, 3, 2000))

# ======== LESSON 5: Applying functions — FizzBuzz ========
# GOAL: Put a small rule in a function, return its answer, and then reuse that
# function for one number or for every number in a loop. This brings together
# function calls, return values, if statements, for loops, and the remainder
# operator (%). Read each task in sequence: welcome message, one-number rule,
# repeated rule, then the extra digit check.
#
# IMPORTANT: Check the combined condition (divisible by both numbers) before
# checking either individual condition. Otherwise, a number such as 21 would
# match the divisible-by-3 condition first and never reach the FizzBuzz case.
# The examples are commented practice code, not a program run automatically.

# The task is to write a Python program that iterates through numbers from 1 up to a specified limit and follows these rules:
# 1. If a number is divisible by 3, output "Fizz".
# 2. If a number is divisible by 7, output "Buzz".
# 3. If a number is divisible by both 3 and 7, output "FizzBuzz".
# 4. Otherwise, output the number itself.
# A number is divisible by another number when the remainder is zero. For
# example, 21 % 3 == 0 and 21 % 7 == 0, so 21 matches the combined case.

# Your First Task:

# Before implementing the FizzBuzz logic, simply write a Python program that displays the following welcome message:

# Output:
# Welcome to FizzBuzz!
# print('Welcome to FizzBuzz!')

# Second Task
# Create a Python function named fizzbuzz that accepts one integer (int) as an argument and checks whether the number is divisible by 3, 7, or both.

# Your function must follow these rules:
# 1. If the number is divisible by 3, return "Fizz".
# 2. If the number is divisible by 7, return "Buzz".
# 3. If the number is divisible by both 3 and 7, return "FizzBuzz".
# 4. If none of these conditions are met, return the original number converted into a string (str).
# Additional Requirements:

# After defining your function:
# 1. Get input from the user using input().
# 2. Convert the input into an integer using int().
# 3. Call the fizzbuzz() function, passing the input number as its argument.
# 4. Print the function's returned value using print().

# print('Welcome to FizzBuzz!')
# get_number = int(input())

# def fizzbuzz(num):
#     if num % 3 == 0 and num % 7 == 0:
#         return "FizzBuzz"
#     if num % 3 == 0:
#         return "Fizz"
#     if num % 7 == 0:
#         return "Buzz"
#     else:
#         return f"{num}"

# fizz_buzz = fizzbuzz(get_number)
# print(fizz_buzz)

# Third Task
# Extend your existing FizzBuzz program by introducing a loop that iterates through numbers starting from 1 up to the number entered by the user.

# For each number in the loop, call your previously created fizzbuzz() function to determine the appropriate FizzBuzz result and display it.

# Requirements:
# 1. Get a number from the user.
# 2. Convert the input into an integer using int().
# 3. Use a for loop to iterate through numbers from 1 up to and including the user's input.
# 4. For each number, call the fizzbuzz() function.
# 5. Print the result returned by the function.
# Example:

# For an input of 7, the expected output is:
# Welcome to FizzBuzz!
# 1
# 2
# Fizz
# 4
# 5
# Fizz
# Buzz


# print('Welcome to FizzBuzz!')
# get_number = int(input())

# for i in range(1, get_number + 1):
#     def fizzbuzz(num):
#         if num % 3 == 0 and num % 7 == 0:
#             return "FizzBuzz"
#         if num % 3 == 0:
#             return "Fizz"
#         if num % 7 == 0:
#             return "Buzz"
#         else:
#             return f"{num}"

#     fizz_buzz = fizzbuzz(i)
#     print(fizz_buzz)

# Final Task
# Extend your existing FizzBuzz program by introducing a new condition called "Almost Fizz".

# The new rule states that any number containing the digit 3, but not divisible by either 3 or 7, should return "Almost Fizz".

# Your updated FizzBuzz function must follow these rules:
# 1. If the number is divisible by both 3 and 7, return "FizzBuzz".
# 2. If the number is divisible by 3, return "Fizz".
# 3. If the number is divisible by 7, return "Buzz".
# 4. If the number contains the digit 3, but is not divisible by 3 or 7, return "Almost Fizz".
# 5. If none of these conditions are met, return the original number as a string (str).
# Important Concepts:

# To check whether a number contains the digit 3, you must:
# - Convert the number into a string using str(num).
# - Use Python's membership operator in to check whether "3" exists inside that string.
# For example:
# "3" in str(num)

# This expression returns True if the digit 3 appears anywhere in the number.
# For example, "3" in str(13) is True, while "3" in str(14) is False. Check
# this extra rule after divisibility rules so a number such as 33 still gets
# the required Fizz result rather than Almost Fizz.

# Additional Note:

# The in operator has different uses:
# - In a for loop, it helps iterate through a sequence.
# - With strings, it checks whether a particular character or substring exists inside another string.
# Your Goal: Practice Python conditional statements, the membership operator (in), string conversion (str()), and combining multiple conditions within a function.


# print('Welcome to FizzBuzz!')
# get_number = int(input())

# for i in range(1, get_number + 1):
#     def fizzbuzz(num):
#         if num % 3 == 0 and num % 7 == 0:
#             return "FizzBuzz"
#         if num % 3 == 0:
#             return "Fizz"
#         if num % 7 == 0:
#             return "Buzz"
#         if "3" in str(num):
#             return "Almost Fizz"
#         else:
#             return f"{num}"

#     fizz_buzz = fizzbuzz(i)
#     print(fizz_buzz)


#     # or

# print('Welcome to FizzBuzz!')

# def fizzbuzz(num):
#     if num % 3 == 0 and num % 7 == 0:
#         return "FizzBuzz"
#     if num % 3 == 0:
#         return "Fizz"
#     if num % 7 == 0:
#         return "Buzz"
#     if "3" in str(num):
#         return "Almost Fizz"
#     else:
#         return f"{num}"

# get_number = int(input())

# for i in range(1, get_number + 1):
#     fizz_buzz = fizzbuzz(i)
#     print(fizz_buzz)

# ======== LESSON 6: Flexible arguments — *args and **kwargs ========
# GOAL: Accept a varying number of values. In a definition, *args collects
# extra positional arguments into a tuple. **kwargs collects extra named
# arguments into a dictionary. The names args and kwargs are conventions; the
# asterisks give these parameters their special behavior.
#
# Read challenge 19 first to practise *args by itself. Then use *args and
# **kwargs together in challenges 20 and 21. In a call, positional arguments
# go before keyword arguments. In a function, a loop can process each value.
# Example: def show_items(*items) receives show_items("pen", "book") as the
# tuple ("pen", "book"). A parameter written as **details receives named
# values in a dictionary, so details.items() can provide each key and value.
# When calculating an average, make sure at least one score was supplied:
# dividing by len(scores) fails when scores is empty.
# Python lets a function accept a flexible number of inputs. `*args` gathers
# extra positional arguments into a tuple; `**kwargs` gathers named arguments
# into a dictionary. These challenges practise each form and combine them.
# Challenge 19: — Flexible Price Calculator

# Objective
# Create a Python function called calculate_total() that uses *args to accept multiple product prices and calculate their total.
# Requirements
# 1. Define a function named calculate_total.
# 2. Use *args to accept any number of prices.
# 3. Use sum() to calculate the total of all prices.
# 4. Return the calculated total using return.
# 5. Call the function three times with different numbers of prices.
# 6. Print each returned result.

# Output
# Your program should produce:
# 1500
# 3500
# 6000

# def calculate_total(*args):
#     total = sum(args)
#     return total

# print(calculate_total(100, 200, 300))
# print(calculate_total(500, 200, 900))
# print(calculate_total(100, 700, 800))


# Challenge 20: — Student Information Manager

# Objective
# Create a function called student_info() that uses both *args and **kwargs to collect and display student information.
# Requirements
# 1. Define a function named student_info().
# 2. Use *args to accept multiple subjects.
# 3. Use **kwargs to accept additional student information.
# 4. Print all the subjects using a for loop.
# 5. Print the additional student information using a for loop with .items().
# 6. Call the function with at least two subjects and three keyword arguments.
# Expected output format
# Your program should produce an output similar to:
# Student Name: Excellence

# Subjects:
# Python
# Cybersecurity
# Software Engineering

# Additional Information:
# Age: 40
# Country: Nigeria
# University: Wellspring University

# def student_info(name, *args, **kwargs):
#     print(f"Student Name: {name}")
#     print("Subjects:")
#     for subject in args:
#         print(subject)
#     print("Additional Information:")
#     for key, value in kwargs.items():
#         print(f"{key.capitalize()}: {value}")

# student_info(
#     "Excellence",
#     "Python",
#     "Cyber Security",
#     "Software Engineering",
#     age=40,
#     country="Nigeria",
#     university="Wellspring University",
# )


# Challenge 21: — Student Performance Calculator

# Combine *args, **kwargs, calculations, and returned values in one practical function.
# Objective
# Create a function named calculate_student_result() that calculates a student's average score and returns the result.
# Requirements
# 1. Define a function named calculate_student_result().
# 2. Use a regular parameter called student_name.
# 3. Use *scores to accept multiple subject scores.
# 4. Use **details to accept additional student information.
# 5. Calculate the total using sum() and the average using len().
# 6. Return the calculated average.
# 7. Call the function with a student's name, at least three scores, and at least two keyword arguments.
# 8. Print the returned average.
# Expected output
# Using these example values:
# - Student: Excellence
# - Scores: 80, 90, 100
# - Country: Nigeria
# - Course: Cyber Security

# Your program should produce:
# Student: Excellence
# Average Score: 90.0
# Country: Nigeria
# Course: Cyber Security

# def calculate_student_result(student_name, *scores, **details):
#     total = sum(scores)
#     avg = total / len(scores)
#     print(f'''
# Student: {student_name}
# Average Score: {avg}
# ''')
#     for key, value in details.items():
#         print(f"{key.capitalize()}: {value}")
#     return avg
# calculate_student_result("Excellence", 80, 90, 100, country="Nigeria", course="Cyber Security")

# ======== LESSON 7: Variable scope ========
# GOAL: Understand where a name can be read or changed. A local variable is
# created inside a function and is normally available only there. A global
# variable is created outside functions. Prefer passing values in and
# returning results; use global only when you specifically need shared state.
#
# The first scope challenge compares a local and global variable that share a
# name. The counter challenges then show how `global` changes a name outside a
# function. Later challenges combine scope with scores, counts, and reports.
# A local name can temporarily have the same spelling as a global name; inside
# the function, Python uses the local one. The `global` keyword is needed only
# when a function assigns a new value to the global name. Reading a global
# value alone does not require that keyword.
# Challenge 22: Local and global variables with the same name

# Write a program that shows what happens when both have the same name:

# Create a global variable called student_name and give it the value "Excellence".
# Create a function called display_student(). Inside it, create a local variable that is also called student_name, give it the value "David", and print it.
# Call the function.
# After the function, print the global student_name.
# Output:
# David
# Excellence
# student_name = "Excellence"

# def student_display():
#     student_name = "David"
#     print(student_name)

# student_display()
# print(student_name)

# Challenge 23: - Global Counter System

# Create a Python function that modifies a global variable using the global keyword.
# Requirements
# 1. Create a global variable:
# counter = 10

# 2. Create a function named increase_counter().

# Inside the function:
# - Use the global keyword to access the global counter.
# - Increase counter by 5.
# - Print the updated counter.
# 3. Call the function twice.

# 4. Outside the function, print the final value of counter.
# Output
# 15
# 20
# 20
# counter = 10

# def increase_counter():
#     global counter
#     counter += 5
#     print(counter)

# increase_counter()
# increase_counter()
# print(counter)

# Challenge 24: — Student Performance Calculator

# Create a function that combines:
# - Global variables.
# - Local variables.
# - The global keyword.
# - Function parameters.
# - Return values.
# Requirements
# 1. Create a global variable:
# total_students = 0

# 2. Create a function named calculate_student_average(student_name, *scores).

# Inside the function:
# - Use global to access total_students.
# - Increase total_students by 1.
# - Calculate the sum of all scores using sum(scores).
# - Calculate the average score.
# - Store the average in a local variable named average.
# - Print the student's name and average.
# - Return the average.

# Output:

# Student: Excellence
# Average: 90.0

# Student: David
# Average: 83.33333333333333

# Returned Average 1: 90.0
# Returned Average 2: 83.33333333333333

# Total Students: 2


# total_students = 0


# def calculate_student_average(student_name, *scores):
#     global total_students

#     total_students += 1

#     total_score = sum(scores)
#     average = total_score / len(scores)

#     print(f"Student: {student_name}")
#     print(f"Average: {average}")
#     print()

#     return average


# result1 = calculate_student_average("Excellence", 80, 90, 100)

# result2 = calculate_student_average("David", 70, 85, 95)

# print(f"Returned Average 1: {result1}")
# print(f"Returned Average 2: {result2}")

# print(f"Total Students: {total_students}")


# Challenge 25: — Personal Information Function
# Create a function that accepts information through parameters and displays it using an f-string.
# 1. Define a function named personal_info.
# 2. It must accept three parameters:
#    - name
#    - age
#    - country
# 3. Inside the function, display all three details using an f-string.
# 4. Call the function using these arguments:
#    - Name: "Excellence"
#    - Age: 14
#    - Country: "Nigeria"
# Expected output:
# Name: Excellence
# Age: 14
# Country: Nigeria


# def personal_info(name, age, country):
#     print(f"""
# Name: {name}
# Age: {age}
# Country: {country}
# """)
# personal_info("Excellence", 14, "Nigeria")


# Challenge 26: Student Average Calculator
# Practise multiple parameters, *args, sum(), len(), and return.

# 1. Define a function named calculate_average.
# 2. It must accept:
#    - student_name as a normal parameter.
#    - *scores to accept multiple scores.
# 3. Calculate the total score using sum().
# 4. Calculate the average using len().
# 5. Return the average using return.
# 6. Call the function with these values:
# calculate_average("Excellence", 80, 90, 100)

# 7. Store the returned value in a variable named average.
# 8. Print the student's name and average.

# Expected output:
# Student: Excellence
# Average: 90.0

# def calculate_average(student_name, *scores):
#     total = sum(scores)
#     average_score = total / len(scores)
#     return average_score

# average = calculate_average("Excellence", 80, 90, 100)

# print(f"Student: Excellence")
# print(f"Average: {average}")


# Challenge 27: Flexible Student Information Manager

# Combine normal parameters, *args, and **kwargs.
# Requirements
# Create a function named student_manager that:
# 1. Accepts student_name as a normal parameter.
# 2. Accepts multiple subjects through *args.
# 3. Accepts additional student information through **kwargs.
# 4. Prints the student's name.
# 5. Uses a for loop to display all subjects.
# 6. Uses another for loop with .items() to display the additional information.
# Call your function with:
# student_manager(    "Excellence",    "Python",    "Cyber Security",    "Software Engineering",    age=56,    country="Nigeria",    university="Wellspring University")


# Expected output:
# Student: Excellence

# Subjects:
# Python
# Cyber Security
# Software Engineering

# Additional Information:
# Age: 56
# Country: Nigeria
# University: Wellspring University

# def student_manager(student_name, *subjects, **kwargs):
#     print(f"Student: {student_name}")
#     print()
#     print("Subjects:")
#     for subject in subjects:
#         print(subject)
#     print()
#     print("Additional Information:")
#     for key, value in kwargs.items():
#         print(f"{key.capitalize()}: {value}")
# student_manager("Excellence", "Python", "Cyber Security", "Software Engineering", age=56, country="Nigeria", university="Wellspring University")

# Challenge 28 — Flexible Shopping Calculator

# Create a shopping calculator that accepts multiple product prices and calculates the final amount after a discount.
# Requirements
# 1. Create a function that accepts a customer's name as a normal parameter.
# 2. Include a default discount of 0.
# 3. Accept multiple product prices using *args.
# 4. Calculate the total using sum().
# 5. Subtract the discount from the total.
# 6. Return the final amount using return.
# 7. Call your function three times:
# # Customer 1"Excellence", 1000, 2000, 3000# Customer 2"David", 5000, 3000, discount=1000# Customer 3"Sarah", 10000, 5000, 2000, discount=2000


# 8. Store each returned result in a separate variable.
# 9. Display each customer's name and final amount.
# Expected output
# Customer: Excellence
# Final Amount: 6000

# Customer: David
# Final Amount: 7000

# Customer: Sarah
# Final Amount: 15000

# def shopping_calculator(customer_name, *prices, discount=0):
#     total = sum(prices)
#     final_amount = total - discount
#     return final_amount

# final_result_1 = shopping_calculator("Excellence", 1000, 2000, 3000)
# final_result_2 = shopping_calculator("David", 5000, 3000, discount=1000)
# final_result_3 = shopping_calculator("Sarah", 10000, 5000, 2000, discount=2000)

# print(f'''
# Customer: Excellence
# Final Amount: {final_result_1}
# ''')

# print(f'''
# Customer: David
# Final Amount: {final_result_2}
# ''')

# print(f'''
# Customer: Sarah
# Final Amount: {final_result_3}
# ''')

# Challenge 29 — Flexible Employee Information Manager
# Build a function that manages employee information using normal parameters, default parameters, and **kwargs.
# Requirements
# Create a function that:
# 1. Accepts employee_name as a normal parameter.
# 2. Accepts department with a default value of "IT".
# 3. Accepts additional employee information using **kwargs.
# 4. Displays the employee's name.
# 5. Displays the department.
# 6. Uses a for loop and .items() to display all additional information.
# 7. Calls the function three times with different employee information.
# Example function calls
# employee_manager(    "Excellence",    department="Cyber Security",    age=29,    country="Nigeria",    experience="Penetration Testing")employee_manager(    "David",    age=30,    country="Ghana",    experience="Software Engineering")employee_manager(    "Sarah",    department="Human Resources",    age=27,    country="Canada")

# Expected output
# Employee: Excellence
# Department: Cyber Security

# Additional Information:
# Age: 29
# Country: Nigeria
# Experience: Penetration Testing

# Employee: David
# Department: IT

# Additional Information:
# Age: 30
# Country: Ghana
# Experience: Software Engineering

# Employee: Sarah
# Department: Human Resources

# Additional Information:
# Age: 27
# Country: Canada


# def employee_manager(employee_name, department="IT", **additional_info):
#     print(f"""
# Employee: {employee_name}
# Department: {department}
# """)

#     print(f"Additional Information")
#     for key, value in additional_info.items():
#         print(f"{key.capitalize()}: {value}")


# employee_manager(
#     "Excellence",
#     department="Cyber Security",
#     age=29,
#     country="Nigeria",
#     experience="Penetration Testing",
# )
# employee_manager("David", age=30, country="Ghana", experience="Software Engineering")
# employee_manager("Sarah", department="Human Resources", age=27, country="Canada")


# Challenge 30 — Student Performance Management System

# Create a function that calculates a student's academic performance while maintaining a global student counter.
# Requirements
# 1. Create a global variable called total_students, initially set to 0.
# 2. Define a function that accepts:
#    - A student's name as a normal parameter.
#    - Multiple scores using *args.
#    - Additional student information using **kwargs.
# 3. Use the global keyword to increase total_students by 1 whenever the function is called.
# 4. Calculate the total score using sum().
# 5. Calculate the average score using len().
# 6. Return the average score.
# 7. Display the student's name, total score, average score, and additional information.
# 8. Call the function for two students.
# 9. Store both returned averages in separate variables.
# 10. Display both returned averages and the final number of students processed.
# Example function calls
# # Student 1"Excellence", 80, 90, 100,country="Nigeria", course="Cyber Security"# Student 2"David", 70, 85, 95,country="Ghana", course="Software Engineering"

# Expected output
# Student: Excellence
# Total Score: 270
# Average Score: 90.0
# Country: Nigeria
# Course: Cyber Security

# Student: David
# Total Score: 250
# Average Score: 83.33333333333333
# Country: Ghana
# Course: Software Engineering

# Returned Average 1: 90.0
# Returned Average 2: 83.33333333333333

# Total Students: 2

# total_student = 0


# def student_performance(student_name, *scores, **more_info):
#     global total_student
#     total_student += 1
#     total_score = sum(scores)
#     avg = total_score / len(scores)
#     print(f"""
# Student: {student_name}
# Total Score: {total_score}
# Average Score: {avg}
# """)
#     for key, value in more_info.items():
#         print(f"{key.capitalize()}: {value}")
#     return avg


# result_1 = student_performance(
#     "Excellence", 80, 90, 100, country="Nigeria", course="Cyber Security"
# )
# result_2 = student_performance(
#     "David", 70, 85, 95, country="Ghana", course="Software Engineering"
# )

# print(f"Returned Average 1: {result_1}")
# print(f"Returned Average 2: {result_2}")
# print()
# print(f"Total Students: {total_student}")


# Challenge 31 — Function-Based Inventory Management

# Build a simple inventory management system using Python functions.
# Requirements
# Create a global variable:
# total_products = 0

# Create a function that:
# 1. Accepts a product name as a normal parameter.
# 2. Accepts product prices using *args.
# 3. Accepts additional product information using **kwargs.
# 4. Uses global to increment total_products each time a product is registered.
# 5. Calculates the total price using sum().
# 6. Calculates the average price using len().
# 7. Returns the average price.
# 8. Displays the product name, total price, average price, and additional information.
# Call the function three times using different products.

# Finally:
# - Store each returned average in a separate variable.
# - Display all three returned averages.
# - Display the total number of products registered.
# Example function calls
# # Product 1"HP Laptop", 500000, 550000, 600000,brand="HP", category="Electronics"# Product 2"Dell Monitor", 150000, 180000,brand="Dell", category="Computer Accessories"# Product 3"Samsung Phone", 300000, 350000, 400000,brand="Samsung", category="Mobile Devices"

# Expected results:
# Product	Total price	Average price
# HP Laptop	1,650,000	550,000
# Dell Monitor	330,000	165,000
# Samsung Phone	1,050,000	350,000

# total_products = 0


# def inventory(product_name, *prices, **additional_info):
#     global total_products
#     total_products += 1
#     total_price = sum(prices)
#     avg_price = total_price / len(prices)

#     print()
#     print(f"Product Name: {product_name}")
#     print(f"Total Price: {total_price}")
#     print(f"Average Price: {avg_price}")

#     for key, value in additional_info.items():
#         print(f"{key.capitalize()}: {value}")
#     print()
#     return avg_price


# inventory("HP Laptop", 500000, 550000, 600000, brand="HP", category="Electronics")

# inventory("Dell Monitor", 150000, 180000, brand="Dell", category="Computer Accessories")

# inventory(
#     "Samsung Phone", 300000, 350000, 400000, brand="Samsung", category="Mobile Devices"
# )

# print(f"Total products registered: {total_products}")


# Challenge 32: — Advanced Student Management System

# you will combine:
# - Global variables.
# - Local variables.
# - *args.
# - **kwargs.
# - Default parameters.
# - return.
# - Conditional statements.
# - Loops.
# - Calculations.
# Scenario
# You are developing a student management system.

# The system should register students, calculate their academic performance, classify their results, and track the total number of registered students.
# Requirements
# Part 1 — Global variables

# Create two global variables:
# total_students = 0total_scores = 0

# Part 2 — Function definition

# Create a function that accepts:
# 1. student_name as a normal parameter.
# 2. *scores for multiple examination scores.
# 3. country with a default value of "Nigeria".
# 4. **additional_info for other student information.
# Part 3 — Calculations

# Inside the function:
# 1. Increment total_students using global.
# 2. Calculate the total score using sum().
# 3. Calculate the average score using len().
# 4. Add the student's total score to the global total_scores.
# 5. Determine the student's grade using conditional statements:
# Average	Grade
# 70 and above	A
# 60–69	B
# 50–59	C
# 45–49	D
# Below 45	F

# Part 4 — Display information

# Display:
# - Student name.
# - Country.
# - Total score.
# - Average score.
# - Grade.
# - Additional information using a for loop.
# Part 5 — Return

# Return the student's average score.

# Part 6 — Function calls

# Register these three students:
# Student	Scores	Country
# Excellence	80, 90, 100	Nigeria
# David	60, 70, 80	Ghana
# Sarah	40, 50, 45	Canada

# Include additional information for each student, such as age, course, or university.

# Part 7 — Final report

# Store each returned average in a separate variable, then display:
# 1. All three returned averages.
# 2. Total registered students.
# 3. Combined total scores of all students.
# Expected final results
# Student	Total score	Average	Grade
# Excellence	270	90.0	A
# David	210	70.0	A
# Sarah	135	45.0	D

# total_students = 0
# total_scores = 0


# def student_management(student_name, *scores, country="Nigeria", **add_info):
#     global total_students
#     total_students += 1
#     student_score = sum(scores)
#     student_avg_score = student_score / len(scores)
#     grade = None
#     global total_scores
#     total_scores += student_score
#     if student_avg_score >= 70:
#         grade = "A"
#     elif student_avg_score >= 60:
#         grade = "B"
#     elif student_avg_score >= 50:
#         grade = "C"
#     elif student_avg_score >= 45:
#         grade = "D"
#     else:
#         grade = "F"
#     print(f"Student Name: {student_name}")
#     print(f"Country: {country}")
#     for key, value in add_info.items():
#         print(f"{key.capitalize()}: {value}")

#     print(f"Student Score: {student_score}")
#     print(f"Student Average Score: {student_avg_score}")
#     print(f"Grade: {grade}")
#     print()
#     return student_avg_score

#     return student_avg_score


# result_1 = student_management(
#     "Excellence", 80, 90, 100,
#     age=40, university="Wellspring University"
# )

# result_2 = student_management(
#     "David", 60, 70, 80,
#     country="Ghana", age=90, university="UNIBEN"
# )

# result_3 = student_management(
#     "Sarah", 40, 50, 45,
#     country="Italy", age=50, university="UNIBEN"
# )


# print(f"Returned Average 1: {result_1}")
# print(f"Returned Average 2: {result_2}")
# print(f"Returned Average 3: {result_3}")

# print(f"Total Score: {total_scores}")
# print(f"Total Students: {total_students}")

# ======== LESSON 8: Breaking a program into multiple functions ========
# GOAL: Give each function one clear job. One function can calculate a total,
# another can calculate an average, and another can choose a grade. Returning
# each result makes the steps easier to follow, reuse, and check separately.
# Start with the student grading challenge, then study the salary and
# allowance examples as longer chains of calculations.
# Follow the data in order: function arguments go in, each function calculates
# and returns one result, the caller saves or passes that result onward, and
# print() presents the finished values. Keeping each calculation in its own
# function makes it easier to check which step produced a wrong answer.

# Challenge 33 - Student Grading System
# The task is to build a small student grading system using three separate functions.

# Function 1: calculate_total(scores)
# - Accept a collection of scores.
# - Use sum() to calculate the total.
# - Return the total.
# Function 2: calculate_average(total, number_of_scores)
# - Accept the total score and number of scores.
# - Calculate the average.
# - Return the average.
# Function 3: determine_grade(average)

# Return the appropriate grade:
# Average	Grade
# 70 and above	A
# 60–69	B
# 50–59	C
# 45–49	D
# Below 45	F

# Test your functions
# Use these scores:
# scores = [80, 90, 100]


# Your program should:
# 1. Calculate the total score.
# 2. Calculate the average score.
# 3. Determine the grade.
# 4. Display all three results.
# Expected output:
# Total Score: 270
# Average Score: 90.0
# Grade: A


# scores = [80, 90, 100]

# def calculate_total(scores):
#     total = sum(scores)
#     return total


# def calculate_avg(total, number_of_scores):
#     avg = total / number_of_scores
#     return avg


# def determine_grade(avg):
#     if avg >= 70:
#         grade = "A"
#     elif avg >= 60:
#         grade = "B"
#     elif avg >= 50:
#         grade = "C"
#     elif avg >= 45:
#         grade = "D"
#     else:
#         grade = "F"

#     return grade

# total = calculate_total(scores)
# avg = calculate_avg(total, len(scores))
# grade = determine_grade(avg)

# print(f"Total Score: {total}")
# print(f"Average Score: {avg}")
# print(f"Grade: {grade}")

# Challenge 34: — Multiple Functions Working Together

# Build an employee salary calculator using separate functions:
# 1. calculate_bonus(salary, bonus_percentage) — calculates and returns the bonus.
# 2. calculate_tax(amount, tax_percentage) — calculates and returns the tax.
# 3. calculate_net_salary(salary, bonus, tax) — calculates and returns the final salary.

# Use these values:
# salary = 400000bonus_percentage = 15tax_percentage = 10


# Your program should display:
# Basic Salary: ₦400000
# Bonus: ₦60000.0
# Tax: ₦46000.0
# Net Salary: ₦414000.0

# salary = 400000
# bonus_percentage = 15
# tax_percentage = 10


# def calculate_bonus(salary, bonus_percent):
#     bonus = salary * (bonus_percent / 100)
#     return bonus


# def calculate_tax(amount, tax_percent):
#     tax = amount * (tax_percent / 100)
#     return tax


# def calculate_net_salary(salary, bonus, tax):
#     net_salary = salary + bonus - tax
#     return net_salary


# bonus = calculate_bonus(salary, bonus_percentage)
# taxable_amount = salary + bonus
# tax = calculate_tax(taxable_amount, tax_percentage)
# net_salary = calculate_net_salary(salary, bonus, tax)

# print(f"Basic Salary: {salary}")
# print(f"Bonus: {bonus}")
# print(f"Tax: {tax}")
# print(f"Net Salary: {net_salary}")


# Challenge 35: Create these four functions:
# 1. calculate_allowances(housing, transport)
# 2. calculate_gross_salary(basic_salary, allowances)
# 3. calculate_tax(gross_salary, tax_percentage)
# 4. calculate_net_salary(gross_salary, tax)
# Use these values:
# basic_salary = 400000housing_allowance = 40000transport_allowance = 20000tax_percentage = 5

# Your expected output:
# Basic Salary: ₦400000
# Total Allowances: ₦60000
# Gross Salary: ₦460000
# Tax: ₦23000.0
# Net Salary: ₦437000.0

# basic_salary = 400000
# housing_allowance = 40000
# transport_allowance = 20000
# tax_percentage = 5

# def calculate_allowance(housing, transportation):
#     total_allowance = housing + transportation
#     return total_allowance

# def calculate_gross_salary(basic_salary, allowances):
#     gross_salary = basic_salary + allowances
#     return gross_salary

# def calculate_tax(gross_salary, tax_percentage):
#     tax = gross_salary * (tax_percentage / 100)
#     return tax

# def calculate_net_salary(gross_salary ,tax):
#     net_salary = gross_salary - tax
#     return net_salary


# allowance = calculate_allowance(housing_allowance, transport_allowance)
# gross_salary = calculate_gross_salary(basic_salary, allowance)
# tax = calculate_tax(gross_salary, tax_percentage)
# net_salary = calculate_net_salary(gross_salary, tax)

# print(f'''
# Basic Salary: {basic_salary}
# Total Allowances: {allowance}
# Gross Salary: {gross_salary}
# Tax: {tax}
# Net Salary: {net_salary}
# ''')


# ======== Calling functions inside other functions ==========

#  Challenge 36 - Student Total and Average Calculator

# Create a Python program containing two functions.

# Function 1: calculate_total()
# - Accept two scores as parameters.
# - Add the two scores together.
# - Return the total.
# Function 2: calculate_average()
# - Accept two scores as parameters.
# - Call calculate_total() from inside itself.
# - Use the returned total to calculate the average.
# - Return the average.
# Expected behaviour
# When you call:
# result = calculate_average(80, 100)print(result)

# Output:
# 90.0

# def calculate_total(s, t):
#   return s + t

# def calculate_average(u, v):
#   total =  calculate_total(u, v)
#   avg = total / 2
#   return avg

# print(calculate_average(80, 100))


#  Challenge 37 - — Employee Salary Calculator

# Create a program containing three functions:

# 1. calculate_bonus(salary, bonus_percentage)
# - Calculate the employee's bonus.
# - Return the bonus.
# 2. calculate_gross_salary(salary, bonus_percentage)
# - Call calculate_bonus() internally.
# - Add the returned bonus to the salary.
# - Return the gross salary.
# 3. calculate_net_salary(salary, bonus_percentage, tax_percentage)
# - Call calculate_gross_salary() internally.
# - Calculate tax on the gross salary.
# - Subtract the tax from the gross salary.
# - Return the net salary.

# Test values
# salary = 500000
# bonus_percentage = 10
# tax_percentage = 5

# Calculations
# Calculation	Result
# Bonus (10%)	50,000
# Gross salary	550,000
# Tax (5% of gross)	27,500
# Net salary	522,500

# Expected output:
# 522500.0

# salary = 500000
# bonus_percentage = 10
# tax_percentage = 5


# def calculate_bonus(salary, bonus_percent):
#     return salary * (bonus_percent / 100)


# def calculate_gross_salary(salary, bonus_percentage):
#     bonus = calculate_bonus(salary, bonus_percentage)
#     gross_salary = bonus + salary
#     return gross_salary


# def calculate_net_salary(salary, bonus_percentage, tax_percent):
#     gross_salary = calculate_gross_salary(salary, bonus_percentage)
#     tax = gross_salary * tax_percent / 100
#     net = gross_salary - tax
#     return net

# print(calculate_net_salary(salary, bonus_percentage, tax_percentage))


#  Challenge 38 — Student Performance Management System
# Build a student performance system using four functions.

# 1. calculate_total(scores)
# - Accept three student scores.
# - Add them together.
# - Return the total.
# 2. calculate_average(scores)
# - Accept the three scores.
# - Call calculate_total() inside the function.
# - Calculate and return the average.
# 3. determine_grade(average)

# Return a grade using these rules:
# Average	Grade
# 70–100	A
# 60–69	B
# 50–59	C
# 45–49	D
# Below 45	F

# 4. display_result(name, score1, score2, score3)
# - Call calculate_average() inside this function.
# - Call determine_grade() using the returned average.
# - Display the student's name, total score, average score, and grade.
# Test data
# student_name = "Excellence"score1 = 85score2 = 90score3 = 95

# Expected output
# Student Name: Excellence
# Total Score: 270
# Average Score: 90.0
# Grade: A


# student_name = "Excellence"
# score_1 = 85
# score_2 = 90
# score_3 = 95


# def calculate_total(score1, score2, score3):
#     return score1 + score2 + score3


# def calculate_average(score1, score2, score3):
#     total = calculate_total(score1, score2, score3)
#     return total / 3


# def determine_grade(average):
#     if average >= 70:
#         return "A"
#     elif average >= 60:
#         return "B"
#     elif average >= 50:
#         return "C"
#     elif average >= 45:
#         return "D"
#     else:
#         return "F"


# def display_result(name, score1, score2, score3):
#     total = calculate_total(score1, score2, score3)
#     avg = calculate_average(score1, score2, score3)
#     grade = determine_grade(avg)
#     message = f"""
# Student Name: {name}
# Total Score: {total}
# Average Score: {avg}
# Grade: {grade}
# """
#     print(message)


# display_result(student_name, score_1, score_2, score_3)


# or using *args


# student_name = "Excellence"
# score_1 = 85
# score_2 = 90
# score_3 = 95


# def calculate_total(*scores):
#     return sum(scores)


# def calculate_average(*scores):
#     total = calculate_total(*scores)
#     return total / len(scores)


# def determine_grade(average):
#     if average >= 70:
#         return "A"
#     elif average >= 60:
#         return "B"
#     elif average >= 50:
#         return "C"
#     elif average >= 45:
#         return "D"
#     else:
#         return "F"


# def display_result(name, *scores):
#     total = calculate_total(*scores)
#     avg = calculate_average(*scores)
#     grade = determine_grade(avg)
#     message = f"""
# Student Name: {name}
# Total Score: {total}
# Average Score: {avg}
# Grade: {grade}
# """
#     print(message)


# display_result(student_name, score_1, score_2, score_3)


#  Challenge 39 - — Student Score Calculator

# Build a program that calculates a student's total score, average score, and grade using separate functions.
# Requirements
# Create these four functions:

# 1. calculate_total(score1, score2, score3)
# - Add the three scores.
# - Return the total.
# 2. calculate_average(total, number_of_scores)
# - Accept the returned total from calculate_total().
# - Calculate and return the average.
# 3. determine_grade(average)
# - Accept the returned average.
# - Return the appropriate grade using these rules:
# Average	Grade
# 70–100	A
# 60–69	B
# 50–59	C
# 45–49	D
# Below 45	F
# 4. display_result(name, score1, score2, score3)
# - Call calculate_total().
# - Pass its returned value into calculate_average().
# - Pass the returned average into determine_grade().
# - Display all the results.
# Test data
# student_name = "Excellence"score1 = 85score2 = 90score3 = 95


# Expected output
# Student Name: Excellence
# Total Score: 270
# Average Score: 90.0
# Grade: A


# student_name = "Excellence"

# score1 = 85
# score2 = 90
# score3 = 95


# def calculate_score(*scores):
#     return sum(scores)


# def calculate_average(total, number_of_scores):
#     return total / number_of_scores


# def determine_grade(average):
#     if average >= 70:
#         return "A"
#     elif average >= 60:
#         return "B"
#     elif average >= 50:
#         return "C"
#     elif average >= 45:
#         return "D"
#     else:
#         return "F"


# def display_result(student_name, number_of_scores, *scores):
#     total = calculate_score(*scores)
#     average = calculate_average(total, number_of_scores)
#     grade = determine_grade(average)
#     print(f"""
# Student Name: {student_name}
# Total Score: {total}
# Average Score: {average}
# Grade: {grade}
# """)


# display_result(student_name, 3, score1, score2, score3)


# ==============Combining Multiple Functions=======================

#  Challenge 40 - Student Result Management System

# Build a student result management system using multiple functions that work together.
# Requirements
# Create these five functions:

# 1. calculate_total(scores)
# - Accept a list of scores.
# - Calculate and return the total.
# 2. calculate_average(total, number_of_subjects)
# - Accept the total and number of subjects.
# - Calculate and return the average.
# 3. determine_grade(average)

# Use these grading conditions:
# Average	Grade
# 70 and above	A
# 60–69	B
# 50–59	C
# 45–49	D
# Below 45	F
# 4. determine_status(grade)
# - If grade is A, B, or C, return "Passed".
# - Otherwise, return "Failed".
# 5. process_student(name, scores)
# This is the main function. It must:
# 1. Call calculate_total().
# 2. Pass the returned total into calculate_average().
# 3. Pass the returned average into determine_grade().
# 4. Pass the returned grade into determine_status().
# 5. Display the student's name, total, average, grade, and status.
# Test data
# Use these values:
# student_name = "Excellence"student_scores = [85, 90, 75, 80, 70]

# Expected output
# Student Name: Excellence
# Total Score: 400
# Average Score: 80.0
# Grade: A
# Status: Passed

# student_name = "Excellence"
# student_scores = [85, 90, 75, 80, 70]


# def calculate_scores_total(scores):
#     return sum(scores)


# def calculate_average(total, number_of_scores):
#     return total / number_of_scores


# def determine_grade(average):
#     if average >= 70:
#         return "A"
#     elif average >= 60:
#         return "B"
#     elif average >= 50:
#         return "C"
#     elif average >= 45:
#         return "D"
#     else:
#         return "F"


# def grade_status(grade):
#     if grade == "A" or grade == "B" or grade == "C":
#         return "PASSED"
#     else:
#         return "FAILED"

# def display_student_results(student_name, scores):
#     total = calculate_scores_total(scores)
#     average = calculate_average(total, len(scores))
#     grade = determine_grade(average)
#     status = grade_status(grade)
#     return student_name, total, average, grade, status

# name, total, average, grade, status = display_student_results(student_name, student_scores)
# print(f"""
# Student Name: {name}
# Total Score: {total}
# Average Score: {average}
# Grade: {grade}
# Status: {status}
# """)

# #  Challenge 41 — Employee Payroll Management System

# Build an employee payroll system that calculates:
# 1. Housing allowance.
# 2. Transport allowance.
# 3. Gross salary.
# 4. Tax.
# 5. Net salary.
# Required functions
# 1. calculate_allowances(housing, transport)
# - Add housing and transport allowances.
# - Return the total allowances.
# 2. calculate_gross_salary(basic_salary, allowances)
# - Add basic salary and total allowances.
# - Return gross salary.
# 3. calculate_tax(gross_salary, tax_percentage)
# - Calculate tax based on gross salary.
# - Return the tax amount.
# 4. calculate_net_salary(gross_salary, tax)
# - Subtract tax from gross salary.
# - Return net salary.
# 5. process_employee(name, basic_salary, housing, transport, tax_percentage)

# This is your main function. It must:
# - Call the other four functions.
# - Pass returned values between functions.
# - Calculate the employee's final net salary.
# - Display all payroll information.
# Test data
# employee_name = "Excellence"basic_salary = 500000housing_allowance = 50000transport_allowance = 30000tax_percentage = 10


# Expected output
# Employee Name: Excellence
# Basic Salary: ₦500000
# Housing Allowance: ₦50000
# Transport Allowance: ₦30000
# Total Allowances: ₦80000
# Gross Salary: ₦580000
# Tax: ₦58000.0
# Net Salary: ₦522000.0


# employee_name = "Excellence"
# basic_salary = 500000
# housing_allowance = 50000
# transport_allowance = 30000
# tax_percentage = 10


# def calculate_allowance(housing, transport):
#     return housing + transport


# def gross_salary(basic_salary, allowance):
#     return basic_salary + allowance


# def calculate_tax(gross_salary, tax_percent):
#     return gross_salary * (tax_percent / 100)


# def calculate_net_salary(gross_salary, tax):
#     return gross_salary - tax


# def process_employee(name, basic_salary, housing, transportation, tax_percentage):
#     allowance = calculate_allowance(housing, transportation)
#     gross = gross_salary(basic_salary, allowance)
#     tax = calculate_tax(gross, tax_percentage)
#     net_salary = calculate_net_salary(gross, tax)
#     return (
#         name,
#         basic_salary,
#         housing,
#         transportation,
#         allowance,
#         gross,
#         tax,
#         net_salary,
#     )


# name, basic_salary, housing, transportation, allowance, gross, tax, net_salary = (
#     process_employee(
#         employee_name,
#         basic_salary,
#         housing_allowance,
#         transport_allowance,
#         tax_percentage,
#     )
# )

# print(f"""
# Employee Name: {name}
# Basic Salary: ₦{basic_salary}
# Housing Allowance: ₦{housing}
# Transport Allowance: ₦{transportation}
# Total Allowances: ₦{allowance}
# Gross Salary: ₦{gross}
# Tax: ₦{tax}
# Net Salary: ₦{net_salary}
# """)


# Challenge 42 — Product Order and Inventory Management System

# Build a product order management system that:
# 1. Calculates the subtotal.
# 2. Calculates a discount.
# 3. Calculates delivery fees.
# 4. Calculates the final payment.
# 5. Checks product availability.
# 6. Updates the remaining inventory after a successful order.
# Required functions
# 1. calculate_subtotal(price, quantity)
# - Multiply price by quantity.
# - Return the subtotal.
# 2. calculate_discount(subtotal, discount_percentage)
# - Calculate the discount.
# - Return the discount amount.
# 3. calculate_delivery_fee(subtotal)
# - If subtotal is below ₦50,000, delivery costs ₦3,000.
# - Otherwise, delivery is free.
# - Return the delivery fee.
# 4. calculate_final_payment(subtotal, discount, delivery_fee)

# - Calculate:
# \[
# \text{Final Payment} = \text{Subtotal} - \text{Discount} + \text{Delivery}
# \]

# - Return the final payment.

# 5. update_inventory(stock, quantity)
# - Subtract the ordered quantity from available stock.
# - Return the remaining stock.
# 6. process_order(product_name, price, quantity, stock, discount_percentage)

# This is your main function.

# It must:
# - Check whether the requested quantity is available.
# - If stock is insufficient, display "Insufficient stock" and stop processing the order.
# - If stock is sufficient, call the other functions.
# - Calculate the final payment.
# - Update the inventory.
# - Display the complete order summary.
# Test data
# product_name = "Laptop"price = 450000quantity = 2stock = 10discount_percentage = 10


# Expected output
# Product: Laptop
# Quantity Ordered: 2
# Original Stock: 10
# Subtotal: ₦900000
# Discount: ₦90000.0
# Delivery Fee: ₦0
# Final Payment: ₦810000.0
# Remaining Stock: 8
# Order Status: Successful

# product_name = "Laptop"
# price = 450000
# quantity = 2
# stock = 10
# discount_percentage = 10

# def calculate_subtotal(price, quantity):
#     return price * quantity

# def calculate_discount(subtotal, discount_percentage):
#     return subtotal * discount_percentage / 100

# def calculate_delivery_fee(subtotal):
#     if subtotal < 50000:
#         return 3000
#     return 0

# def calculate_final_payment(subtotal, discount, delivery_fee):
#     return subtotal - discount + delivery_fee

# def update_inventory(stock, quantity):
#     return stock - quantity

# def process_order(product_name, price, quantity, stock, discount_percentage):
#     if quantity > stock:
#         print("Insufficient stock")
#         return
#     subtotal = calculate_subtotal(price, quantity)
#     discount = calculate_discount(subtotal, discount_percentage)
#     delivery_fee = calculate_delivery_fee(subtotal)
#     final_payment = calculate_final_payment(subtotal, discount, delivery_fee)
#     remaining_stock = update_inventory(stock, quantity)
#     return (product_name, quantity, stock, subtotal, discount, delivery_fee, final_payment, remaining_stock, "Order Status: Successful")

# name, quantity, stock, subtotal, discount, delivery_fee, final_payment, remaining_stock, message = process_order(product_name, price, quantity, stock, discount_percentage)

# print(f"""
# Product: {name}
# Quantity Ordered: {quantity}
# Original Stock: {stock}
# Subtotal: ₦{subtotal}
# Discount: ₦{discount}
# Delivery Fee: ₦{delivery_fee}
# Final Payment: ₦{final_payment}
# Remaining Stock: {remaining_stock}
# {message}
# """)


# Challenge 43: — Practical Function Challenges

# Objective: Build a program that processes a student's academic results using multiple functions.
# Requirements
# Create the following functions:
# 1. calculate_total(scores) — calculates and returns the total marks.
# 2. calculate_average(total, number_of_subjects) — calculates and returns the average.
# 3. determine_grade(average) — determines the student's grade:
#    - 70 and above: A
#    - 60–69: B
#    - 50–59: C
#    - 45–49: D
#    - Below 45: F
# 4. determine_status(average) — returns "Passed" if the average is at least 50; otherwise, returns "Failed".
# 5. process_student(name, scores) — calls the other functions, collects their returned values, and returns the student's complete result.
# 6. display_result(result) — receives the returned result and displays it.
# Test data
# student_name = "Excellence"scores = [85, 90, 75, 80, 70]

# Expected output
# Student Name: Excellence
# Total Score: 400
# Average Score: 80.0
# Grade: A
# Status: Passed

# student_name = "Excellence"
# scores = [85, 90, 75, 80, 70]


# def calculate_total(scores):
#   return sum(scores)


# def calculate_average(total, number_of_scores):
#     return total / number_of_scores


# def determine_grade(average):
#     if average >= 70:
#         return "A"
#     elif average >= 60:
#         return "B"
#     elif average >= 50:
#         return "C"
#     elif average >= 45:
#         return "D"
#     else:
#         return "F"


# def determine_grade_status(grade):
#     if grade in ("A", "B", "C"):
#         return "PASSED"
#     return "FAILED"


# def process_student_data(name, scores):
#     total = calculate_total(scores)
#     average = calculate_average(total, len(scores))
#     grade = determine_grade(average)
#     status = determine_grade_status(grade)
#     return {
#         "name": name,
#         "total": total,
#         "average": average,
#         "grade": grade,
#         "status": status,
#     }


# def display_student_data(result):
#     message = f"""
# Student Name: {result['name']}
# Total Score: {result['total']}
# Average Score: {result['average']}
# Grade: {result['grade']}
# Status: {result['status']}
# """
#     print(message)

# result = process_student_data(student_name, scores)
# display_student_data(result)


# or using for loops and returning a tuple

# student_name = "Excellence"
# scores = [85, 90, 75, 80, 70]


# def calculate_total(scores):
#     """ Using for loops."""
#     total = 0
#     for score in scores:
#         total += score
#     return total


# def calculate_average(total, number_of_scores):
#     return total / number_of_scores


# def determine_grade(average):
#     if average >= 70:
#         return "A"
#     elif average >= 60:
#         return "B"
#     elif average >= 50:
#         return "C"
#     elif average >= 45:
#         return "D"
#     else:
#         return "F"


# def determine_grade_status(grade):
#     if grade in ("A", "B", "C"):
#         return "PASSED"
#     return "FAILED"


# def process_student_data(name, scores):
#     total = calculate_total(scores)
#     average = calculate_average(total, len(scores))
#     grade = determine_grade(average)
#     status = determine_grade_status(grade)
#     return name, total, average, grade, status


# def display_student_data(result):
#     name, total, average, grade, status = result
#     print(f"""
# =====================STUDENT RESULT================
# Student Name: {name}
# Total Score: {total}
# Average Score: {average}
# Grade: {grade}
# Status: {status}
# ===================================================
# """)


# result = process_student_data(student_name, scores)
# display_student_data(result)


# Challenge 44 — Challenge 2: Employee Payroll Management System

# Build a payroll management program that calculates an employee's gross salary, tax deduction, and final net salary using multiple functions.
# 1. Requirements
# Create the following functions:

# 1. calculate_allowances(housing, transport)
# - Adds housing and transport allowances.
# - Returns the total allowances.
# 2. calculate_gross_salary(basic_salary, allowances)
# - Adds basic salary and total allowances.
# - Returns gross salary.
# 3. calculate_tax(gross_salary, tax_percentage)
# - Calculates tax based on gross salary.
# - Returns the tax amount.

# 4. calculate_net_salary(gross_salary, tax)
# - Subtracts tax from gross salary.
# - Returns net salary.
# 5. process_employee(name, basic_salary, housing, transport, tax_percentage)
# - Calls the other calculation functions.
# - Collects the returned values.
# - Returns the employee's payroll information.
# 6. display_payroll(result)
# - Receives the returned payroll information.
# - Displays the employee's payroll summary.
# 2. Test data
# Use these values:
# employee_name = "Excellence"basic_salary = 500000housing_allowance = 50000transport_allowance = 30000tax_percentage = 10


# 3. Expected output
# Employee Name: Excellence
# Basic Salary: ₦500000
# Housing Allowance: ₦50000
# Transport Allowance: ₦30000
# Total Allowances: ₦80000
# Gross Salary: ₦580000
# Tax Deduction: ₦58000
# Net Salary: ₦522000


# employee_name = "Excellence"
# basic_salary = 500000
# housing_allowance = 50000
# transport_allowance = 30000
# tax_percentage = 10


# def calculate_allowance(housing, transportation):
#     return housing + transportation


# def calculate_gross_salary(basic_salary, allowance):
#     return basic_salary + allowance


# def calculate_tax(gross, tax_percent):
#     return gross * (tax_percent / 100)


# def calculate_net_salary(gross, tax):
#     return gross - tax


# def process_employee_data(name, basic_salary, housing, transportation, tax_percentage):
#     allowance = calculate_allowance(housing, transportation)
#     gross = calculate_gross_salary(basic_salary, allowance)
#     tax = calculate_tax(gross, tax_percentage)
#     net_salary = calculate_net_salary(gross, tax)
#     """ "==========Using Tuple method==========="""
#     return (
#         name,
#         basic_salary,
#         housing,
#         transportation,
#         allowance,
#         gross,
#         tax,
#         net_salary,
#     )


# def display_data(result):
#     name, basic_salary, housing, transportation, allowance, gross, tax, net_salary = (
#         result
#     )
#     print(f"""
# =========EMPLOYEE PAYROLL====================
# Employee Name: {name}
# Basic Salary: ₦{basic_salary}
# Housing Allowance: ₦{housing}
# Transport Allowance: ₦{transportation}
# Total Allowances: ₦{allowance}
# Gross Salary: ₦{gross}
# Tax Deduction: ₦{tax}
# Net Salary: ₦{net_salary}
# =====================================================
# """)


# result = process_employee_data(
#     employee_name, basic_salary, housing_allowance, transport_allowance, tax_percentage
# )
# display_data(result)


# Challenge 45 — Challenge 3: Product Order Management System

# Build a product-ordering system that calculates payments, checks inventory, processes orders, and updates available stock.

# This challenge combines function composition, conditional statements, loops (optional), tuple/dictionary returns, and guard clauses.
# 2. Requirements
# Create the following functions:

# 1. calculate_subtotal(price, quantity)
# - Multiplies product price by quantity.
# - Returns the subtotal.
# 2. calculate_discount(subtotal, discount_percentage)
# - Calculates the discount amount.
# - Returns the discount.

# 3. calculate_delivery_fee(subtotal)
# - If subtotal is below ₦50,000, delivery costs ₦3,000.
# - Otherwise, delivery is free.
# - Returns the delivery fee.
# 4. calculate_final_payment(subtotal, discount, delivery_fee)
# - Calculates the final amount payable.
# - Returns the final payment.

# 5. update_inventory(stock, quantity)
# - Subtracts the ordered quantity from available stock.
# - Returns the remaining stock.
# 6. process_order(product_name, price, quantity, stock, discount_percentage)

# This is the main processing function. It must:
# 1. Check whether the requested quantity exceeds available stock.
# 2. If stock is insufficient, reject the order.
# 3. Otherwise, call the calculation functions.
# 4. Update the inventory.
# 5. Return the order information.
# 7. display_order(result)
# - Receives the returned order information.
# - Displays the complete order summary.
# 3. Test data
# Use these values:
# product_name = "Laptop"price = 450000quantity = 2stock = 10discount_percentage = 10


# 4. Expected output
# Product: Laptop
# Price Per Unit: ₦450000
# Quantity Ordered: 2
# Original Stock: 10
# Subtotal: ₦900000
# Discount: ₦90000
# Delivery Fee: ₦0
# Final Payment: ₦810000
# Remaining Stock: 8
# Order Status: Successful


# 5. Additional test
# Your program must also handle insufficient stock.

# Try these values separately:
# quantity = 15stock = 10

# Expected result:
# Insufficient stock


# product_name = "Laptop"
# price = 450000
# quantity = 2
# stock = 10
# discount_percentage = 10


# def calculate_subtotal(price, quantity):
#     return price * quantity


# def calculate_discount(subtotal, discount_percentage):
#     return subtotal * (discount_percentage / 100)


# def calculate_delivery_fee(subtotal):
#     if subtotal < 50000:
#         return 3000
#     return 0


# def calculate_final_payment(subtotal, discount, delivery_fee):
#     return subtotal - discount + delivery_fee


# def update_inventory(stock, quantity):
#     return stock - quantity


# def processing_order(name, price, quantity, stock, discount_percentage):
#     if quantity > stock:
#         return {

#             "status": "FAILED",
#             "payment_message": "Insufficient Stock",
#         }

#     subtotal = calculate_subtotal(price, quantity)
#     discount = calculate_discount(subtotal, discount_percentage)
#     delivery_fee = calculate_delivery_fee(subtotal)
#     updated_inventory = update_inventory(stock, quantity)
#     final_payment = calculate_final_payment(subtotal, discount, delivery_fee)

#     return {
#         "prod_name": name,
#         "price": price,
#         "quantity": quantity,
#         "stock": stock,
#         "subtotal": subtotal,
#         "discount": discount,
#         "delivery_fee": delivery_fee,
#         "final_payment": final_payment,
#         "updated_inventory": updated_inventory,
#         "payment_message": "Successful",
#         "status":"Done"
#     }


# def display_data(result):
#     if result["status"] == "FAILED":
#         return f"""
# Order: {result["status"]}
# Message: {result["payment_message"]}
# """
#     message = f"""
# Product: {result["prod_name"]}
# Price Per Unit: ₦{result["price"]}
# Quantity Ordered: {result["quantity"]}
# Original Stock: {result["stock"]}
# Subtotal: ₦{result["subtotal"]}
# Discount: ₦{result["discount"]}
# Delivery Fee: ₦{result["delivery_fee"]}
# Final Payment: ₦{result["final_payment"]}
# Remaining Stock: {result["updated_inventory"]}
# Order Status: {result["payment_message"]}
# Transaction: {result["status"]}
# """
#     return message


# result = processing_order(product_name, price, quantity, stock, discount_percentage)
# print(display_data(result))


# Challenge 46 — Advanced Integrated Management System

# Build an integrated Employee Performance and Bonus Management System.

# This program will combine:
# - Multiple function definitions.
# - Function orchestration.
# - Passing returned values between functions.
# - Lists and loops.
# - Conditional statements.
# - Tuple or dictionary returns.
# - Guard clauses.
# - Data processing and formatted output.
# You'll be building a complete workflow rather than isolated calculations.
# 2. Scenario
# A company wants a program that evaluates employees based on their performance scores and calculates their bonuses.

# Each employee has:
# - A name.
# - A basic salary.
# - A list of performance scores.
# - A bonus percentage determined by their average score.
# Bonus policy
# Average score	Grade	Bonus
# 90–100	A	20%
# 80–89	B	15%
# 70–79	C	10%
# 60–69	D	5%
# Below 60	F	0%
# An employee must have an average score of at least 60 to pass.
# 3. Required functions
# Create these functions:

# 1. calculate_total(scores)
# - Accepts a list of performance scores.
# - Calculates and returns their total.
# 2. calculate_average(total, number_of_scores)

# - Calculates and returns the average score.

# 3. determine_grade(average)

# - Determines the employee's grade using the grading table.

# 4. determine_bonus_percentage(grade)

# - Returns the appropriate bonus percentage based on the grade.

# 5. calculate_bonus(basic_salary, bonus_percentage)

# - Calculates and returns the employee's bonus.

# \[
# Bonus = \frac{Basic\ Salary \times Bonus\ Percentage}{100}
# \]

# 6. calculate_final_salary(basic_salary, bonus)
# - Adds the bonus to the basic salary.
# - Returns the final salary.
# 7. process_employee(name, basic_salary, scores)

# This is the main orchestration function.

# It must:
# 1. Check whether the employee has performance scores.
# 2. If the score list is empty, reject the processing.
# 3. Calculate the total score.
# 4. Calculate the average.
# 5. Determine the grade.
# 6. Determine the bonus percentage.
# 7. Calculate the bonus.
# 8. Calculate the final salary.
# 9. Determine whether the employee passed or failed.
# 10. Return all employee information.
# 8. display_employee_result(result)
# - Receives the returned employee information.
# - Displays the complete report.
# - Handles rejected processing appropriately.
# 4. Test data
# Use these values:
# employee_name = "Excellence"basic_salary = 500000performance_scores = [90, 85, 95, 80, 90]


# 5. Expected output
# Employee Performance Report

# Employee Name: Excellence
# Basic Salary: ₦500000
# Performance Scores: [90, 85, 95, 80, 90]
# Total Score: 440
# Average Score: 88.0
# Grade: B
# Bonus Percentage: 15%
# Bonus Amount: ₦75000
# Final Salary: ₦575000
# Performance Status: PASSED


# 6. Additional test cases
# Your program should also handle these situations:

# Test A — Empty performance scores
# performance_scores = []


# Expected: Reject processing with an appropriate message.

# Test B — Failing performance
# employee_name = "David"basic_salary = 300000performance_scores = [40, 50, 45, 55, 50]


# Expected calculations:
# - Average: 48.0
# - Grade: F
# - Bonus: ₦0
# - Final salary: ₦300,000
# - Performance status: FAILED

# employee_name = "Excellence"
# basic_salary = 500000
# performance_scores = [60, 70, 80, 90]


# def calculate_total(scores):
#     """using the in-built sun()"""
#     return sum(scores)

#     """or using for loops"""
#     """total = 0
#     for score in scores:
#         total+=score
#     return total"""

# def calculate_average(total, number_of_scores):
#     return total / number_of_scores


# def determine_grade(average):
#     if average >= 90:
#         return "A"
#     elif average >= 80:
#         return "B"
#     elif average >= 70:
#         return "C"
#     elif average >= 60:
#         return "D"
#     else:
#         return "F"


# def bonus_percentage(grade):
#     if grade == "A":
#         return 20
#     elif grade == "B":
#         return 15
#     elif grade == "C":
#         return 10
#     elif grade == "D":
#         return 5
#     else:
#         return 0


# def calculate_bonus(basic_salary, bonus_percent):
#     return basic_salary * (bonus_percent / 100)


# def calculate_final_salary(basic_salary, bonus):
#     return basic_salary + bonus


# def process_employee_data(name, basic_salary, scores):
#     if len(scores) == 0:
#         return {
#             "employee_name": name,
#             "message": "REJECTED: no performance scores provided",
#         }

#     total = calculate_total(scores)
#     average = calculate_average(total, len(scores))
#     grade = determine_grade(average)
#     bonus_percent = bonus_percentage(grade)
#     bonus = calculate_bonus(basic_salary, bonus_percent)
#     final_salary = calculate_final_salary(basic_salary, bonus)

#     message = "PASSED" if average >= 60 else "FAILED"

#     return {
#         "employee_name": name,
#         "basic_salary": basic_salary,
#         "scores": scores,
#         "total_score": total,
#         "average": average,
#         "grade": grade,
#         "bonus_percentage": bonus_percent,
#         "bonus": bonus,
#         "final_salary": final_salary,
#         "message": message,
#     }


# def display_processed_data(result):
#     if "total_score" not in result:
#         return f"""
# Employee Name: {result["employee_name"]}
# Status: {result["message"]}
# """
#     return f"""
# Employee Performance Report

# Employee Name: {result["employee_name"]}
# Basic Salary: {result["basic_salary"]}
# Performance Scores: {result["scores"]}
# Total Score: {result["total_score"]}
# Average Score: {result["average"]}
# Grade: {result["grade"]}
# Bonus Percentage: {result["bonus_percentage"]}%
# Bonus Amount: ₦{result["bonus"]}
# Final Salary: ₦{result["final_salary"]}
# Performance Status: {result["message"]}
# """


# result = process_employee_data(employee_name, basic_salary, performance_scores)
# print(display_processed_data(result))
