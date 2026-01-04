# # ===============================
# # Python Tuples Complete Example
# # ===============================

# # 1. Tuple creation
# empty_tuple = ()
# single_tuple = (5,)        # Single element tuple, comma is necessary
# numbers = (1, 2, 3, 4)
# mixed = (1, "Hello", 3.5, True)

# print("Empty tuple:", empty_tuple)
# print("Single element tuple:", single_tuple)
# print("Numbers tuple:", numbers)
# print("Mixed tuple:", mixed)
# print()

# # 2. Accessing tuple elements (Indexing & Slicing)
# my_tuple = (10, 20, 30, 40, 50)
# print("First element:", my_tuple[0])
# print("Last element:", my_tuple[-1])
# print("Slicing 1 to 4:", my_tuple[1:4])
# print("First 3 elements:", my_tuple[:3])
# print("Every 2nd element:", my_tuple[::2])
# print()

# # 3. Tuple methods
# my_tuple2 = (1, 2, 3, 2, 4, 2)
# print("Count of 2:", my_tuple2.count(2))
# print("Index of 3:", my_tuple2.index(3))
# print()
# # ===============================
# # Python Tuple Unpacking - Complete Guide
# # ===============================

# # 1. Basic Unpacking
# person = ("Alice", 25, "Engineer")      # Tuple with 3 elements
# name, age, profession = person          # Unpacking tuple into 3 variables
# print("Basic Unpacking:")
# print("Name:", name)                     # Output: Alice
# print("Age:", age)                       # Output: 25
# print("Profession:", profession)         # Output: Engineer
# print()

# # 2. Ignoring values (using _)
# data = (10, 20, 30, 40)                 # Tuple with 4 elements
# a, b, _, d = data                        # Ignore third element using _
# print("Ignoring values using _:")
# print("a:", a)                           # Output: 10
# print("b:", b)                           # Output: 20
# print("d:", d)                           # Output: 40
# print()

# # 3. Extended unpacking (using *)
# numbers = (1, 2, 3, 4, 5)               # Tuple with 5 elements
# first, *middle, last = numbers           # *middle captures all middle elements
# print("Extended Unpacking:")
# print("First:", first)                   # Output: 1
# print("Middle:", middle)                 # Output: [2, 3, 4]
# print("Last:", last)                     # Output: 5
# print()

# # 4. Nested Tuple Unpacking
# nested = ("Bob", (20, "Student"))        # Tuple containing another tuple
# name, (age, profession) = nested         # Unpack inner tuple directly
# print("Nested Tuple Unpacking:")
# print("Name:", name)                     # Output: Bob
# print("Age:", age)                       # Output: 20
# print("Profession:", profession)         # Output: Student
# print()

# # 5. Swapping variables using tuple unpacking
# x = 5
# y = 10
# print("Before swap: x =", x, "y =", y)   # Output: 5, 10
# x, y = y, x                               # Swap using tuple unpacking
# print("After swap: x =", x, "y =", y)    # Output: 10, 5
# print()

# # 6. Unpacking from function return
# def get_person():
#     return ("Charlie", 30, "Designer")   # Function returns a tuple

# name, age, profession = get_person()     # Unpack returned tuple directly
# print("Unpacking from function return:")
# print("Name:", name)                     # Output: Charlie
# print("Age:", age)                       # Output: 30
# print("Profession:", profession)         # Output: Designer
# print()

# # 7. Iterating and unpacking tuples in a list
# people = [("Alice", 25), ("Bob", 30), ("Charlie", 35)]  # List of tuples
# print("Iterating and unpacking tuples in a list:")
# for name, age in people:                    # Unpack each tuple in loop
#     print(f"{name} is {age} years old")    # Print values
# print()

# # 8. Summary of Tuple Unpacking
# print("Tuple Unpacking Summary:")
# print("""
# - Basic unpacking: assign tuple elements to variables
# - Ignoring values: use _ for unwanted elements
# - Extended unpacking: use * to capture multiple elements
# - Nested unpacking: unpack inner tuples directly
# - Swapping variables: x, y = y, x
# - Unpacking from functions: return tuple and assign
# - Iterating tuples: for a, b in list_of_tuples
# """)
