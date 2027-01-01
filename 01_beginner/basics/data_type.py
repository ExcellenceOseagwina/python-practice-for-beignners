
# ==================================================
# LESSON: PYTHON DATA TYPES
# This file explains different built-in data types
# in Python with examples.
# ==================================================


# 1. NUMERIC DATA TYPES

# int ---> Integer values
age = 25

# float ---> Decimal values
height = 5.9

# complex ---> Complex numbers
number = 3 + 4j

# 2. TEXT DATA TYPE

# str ---> String (text enclosed in quotes)
name = "John"

# 3. BOOLEAN DATA TYPE

# bool ---> True or False values
is_student = True

# 4. SEQUENCE DATA TYPES

# list ---> Ordered and mutable collection
fruits = ["apple", "banana", "mango"]

# tuple ---> Ordered and immutable collection
colors = ("red", "green", "blue")

# range ---> Sequence of numbers
numbers = range(5)

# 5. SET DATA TYPES

# set ---> Unordered collection of unique elements
# set does not allow duplicate values
unique_numbers = {1, 2, 3, 4}

# 6. MAPPING DATA TYPE

# dict ---> Stores data in key-value pairs
student = {
    "name": "John",
    "age": 25
}

# NoneType ---> Represents the absence of a value
result = None

# 9. CHECKING DATA TYPES USING type()

print("Data Type of age:", type(age))
print("Data Type of height:", type(height))
print("Data Type of number:", type(number))
print("Data Type of name:", type(name))
print("Data Type of is_student:", type(is_student))
print("Data Type of fruits:", type(fruits))
print("Data Type of colors:", type(colors))
print("Data Type of numbers:", type(numbers))
print("Data Type of unique_numbers:", type(unique_numbers))
print("Data Type of student:", type(student))
print("Data Type of result:", type(result))
