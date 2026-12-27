# problem 1: Looks fine, right? Now try: print(average([]))
# def average(numbers):
#     total = 0

#     for number in numbers:
#         total += number

#     return total / len(numbers)


# numbers = [10, 20, 30, 40]
# print("Average:", average(numbers))

#                                   solutionnnnnnnn:
# def average(numbers):
#     total = 0
#     if not numbers:
#         print("Input not provided!")
#         return
#     for number in numbers:
#         total += number

#     return total / len(numbers)


# numbers = [10, 20, 30, 40]
# print("Average:", average([]))


# problem 2: The programmer intended to apply a 10% discount.Find the bug.
# cart = {
#     "apple": 50,
#     "banana": 30,
#     "milk": 60
# }

# total = 0

# for item in cart:
#     total += cart[item]

# print("Total:", total)

# discount = 10
# total = total - discount / 100

# print("Final:", total)

#                        solutionnnnnn:
# cart = {
#     "apple": 50,
#     "banana": 30,
#     "milk": 60
# }

# total = 0

# for item, price in cart.items():
#     total += price

# print("Total:", total)

# discount = 10
# total = total * (1 - discount / 100)

# print("Final:", total)


# problem 3: The requirements are:
# - At least 8 characters
# - Contains a letter
# - Contains a number
# Why doesn't the program correctly enforce those requirements?
# password = input("Enter password: ")

# if len(password) < 8:
#     print("Password is too short")
# elif password.isdigit():
#     print("Password is valid")
# elif password.isalpha():
#     print("Password is valid")
# else:
#     print("Password is invalid")

#                                      solutionnnnnn:
# password = input("Enter password: ")

# if len(password) < 8:
#     print("Password is too short")
# elif not any(character.isalpha() for character in password) or not any(character.isdigit() for character in password):
#     print("Password must contain a letter and a number")

# else:
#     print("Password is valid")


# problem 4: The programmer wants to remove all even numbers.
# Fix it without simply writing a completely different program.
# This is a particularly useful debugging exercise because it teaches you to recognize problems caused by modifying a collection while iterating over it.
# numbers = [1, 2, 3, 4, 5, 6, 7, 8]

# for number in numbers:
#     if number % 2 == 0:
#         numbers.remove(number)

# print(numbers)

#                            solutionnnnnnnnnnn
# numbers = [1, 2, 3, 4, 5, 6, 7, 8]

# for number in numbers[:]:
#     if number % 2 == 0:
#         numbers.remove(number)

# print(numbers)


# problem 5: Mutable Default Argument. Actual behavior is different.Figure out why.
# Expected:
# ["apple"]
# ["banana"]
# ["orange"]
# def add_item(item, items=[]):
#     items.append(item)
#     return items


# print(add_item("apple"))
# print(add_item("banana"))
# print(add_item("orange"))

#                              solutionnnnnnnnn
# def add_item(item, items=None):
#     if items is None:
#         items = []
#     items.append(item)
#     return items


# print(add_item("apple"))
# print(add_item("banana"))
# print(add_item("orange"))

# questionnnn
# numbers = [1, 2, 2, 3, 3, 3, 4]
# frequency = {}

# for num in numbers:
#     frequency[num] += 1

# print(frequency)
# answerrrr
# frequency = dict.fromkeys(numbers, 0)
# for num in numbers:
#     frequency[num] += 1

# print(frequency)

# Someone wrote this function to collect employee names:


# def get_employee_names(employees):
#     names = []

#     for employee in employees:
#         names.append(employee["name"])

#     return names


# employees = [
#     {"name": "Aisha"},
#     {"name": "Rahul"},
#     {"name": "Sara"}
# ]
# result = get_employee_names(employees)
# print(result)
