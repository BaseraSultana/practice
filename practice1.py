# to find the largest number without max() function.
# numbers = [12, 45, 7, 89, 23, 56]
# largest = numbers[0]
# for i in numbers:
#     if i > largest:
#         largest = i

# print(largest)

# TO FIND THE NUMBER OF EVEN NUMBERS IN THE LIST
# numbers = [2, 7, 10, 13, 18, 21, 24, 31]
# even = []
# for i in numbers:
#     if i % 2 == 0:
#         even.append(i)

# print(len(even))

#  REVERSE STRING
# poo = "python"
# qoo = ""
# i = len(poo) - 1
#     while i >= 0:
#         qoo += poo[i]
#         i -= 1

# print(qoo)
# poo = "python"
# qoo = ""
# i = 0
# while i <= len(poo)-1:
#     qoo += poo[i]
#     i += 1

# print(qoo)

# COUNT THE VOWELS IN A STRING
# def count_vowels(text):
#     even = []
#     for num in text:
#         if num in "aeiou":
#             even.append(num)

#     print(len(even))


# count_vowels("cybersecurity")

# DICTIONARY
# student = {
#     "name": "Basera",
#     "age": 17,
#     "course": "Computer Science"
# }
# print(student.get("name"))
# student["age"] = 18
# # his or that
# # student.update({"age" : 18})
# student.update({"city": "Hyderabad"})
# print(student.items())

# FUNCTION TO CHECK IF A NUMBER IS PRIME
# def is_prime(n):
#     if n <= 1:
#         return False
#     if n == 2:
#         return True
#     if n % 2 == 0:
#         return False

#     # Check odd divisors up to sqrt(n)
#     for i in range(3, int(n**0.5) + 1, 2):
#         if n % i == 0:
#             return False
#     return True


# # practice
# # Test the function
# print(is_prime(7))      # True
# print(is_prime(10))     # False
# print(is_prime(2))      # True
# print(is_prime(1))      # False

# REMOVE DUPLICATES WITHOUT USING SETS
# numbers = [1, 2, 2, 3, 4, 4, 5, 5, 5]
# unique = []
# for i in numbers:
#     if i not in unique:
#         unique.append(i)

# print(unique)

# SECOND LARGEST DISTINCT NUMBER:
# numbers = [10, 25, 7, 40, 32, 40, 15]
# largest = None
# second_largest = None
# for num in numbers:
#     if num == largest:
#         continue

#     if largest is None or num > largest:
#         second_largest = largest
#         largest = num
#     elif second_largest is None or num > second_largest:
#         second_largest = num

# print(second_largest)
# if len(numbers) < 2:
#     print("Not enough elements")
# else:
#     largest = second = numbers[0]

#     for num in numbers:
#         if num > largest:
#             second = largest
#             largest = num
#         elif num > second and num != largest:
#             second = num

#     print(second)

# FREQUENCY COUNTER
# text = "banana"
# count = {}

# for char in text:
#     count[char] = count.get(char, 0) + 1

# print(count)

# PALINDROME
# def is_palindrome(text):
#     if text[::-1] == text:
#         return True
#     else:
#         return False
#     return True


# print(is_palindrome("madam"))

# FIZZ BUZZ
# for i in range(1, 101):
#     if i % 3 and i % 5 == 0:
#         print("FIZZBUZZ")
#     elif i % 3 == 0:
#         print("FIZZ")
#     elif i % 5 == 0:
#         print("BUZZ")
#     else:
#         print(i)

# TWO SUM

# def two_sum(numbers, target):
#     pairs = []
#     for first_index in range(len(numbers)):
#         for second_index in range(first_index + 1, len(numbers)):
#             if numbers[first_index] + numbers[second_index] == target:
#                 pairs.append([first_index, second_index])

#     return pairs


# print(two_sum([2, 7, 11, 6, 5, 4, 15, 3], 9))

# MOVE ZEROS TO THE END
# def move_zeroes(numbers):
#     # numbers = [0, 1, 0, 3, 12]
#     new = []
#     zeroes = []
#     for num in numbers:
#         if num != 0:
#             new.append(num)
#         if num == 0:
#             zeroes.append(num)

#     print(new+zeroes)


# move_zeroes([0, 1, 0, 3, 12])

# FIND THE MISSING NUMBER
# def missing_num(numbers):
#     diff1 = numbers[1]-numbers[0]
#     diff2 = numbers[len(numbers)-1] - numbers[len(numbers)-2]
#     diff3 = numbers[len(numbers)-3] - numbers[len(numbers)-4]
#     # diff4 = numbers[len(numbers)-2] - numbers[len(numbers)-3]
#     if diff1 == diff2:
#         diff1 = diff2
#     if diff2 == diff3:
#         diff1 = diff2
#     if diff3 == diff1:
#         diff1 = diff3
#     # elif diff2 == diff4:
#     #     diff1 = diff4

#     for num in range(numbers[0], numbers[len(numbers)-1]+1, diff1):
#         if num not in numbers:
#             print(num)


# missing_num([3, 5, 7, 9, 13])
# missing_num([2, 4, 6, 8, 10, 14])

# ANAGRAM CHECKER
# def are_anagrams(str1, str2):
#     s1 = []
#     s2 = []
#     for i in str1.lower():
#         s1.append(i)

#     for j in str2.lower():
#         s2.append(j)

#     if sorted(s1) == sorted(s2):
#         print(True)
#     else:
#         print(False)

#  ANOTHER WAY TO CHECK ANAGRAMS
#     if sorted(str1.lower()) == sorted(str2.lower()):
#         print(True)
#     else:
#         print(False)

# are_anagrams("listen", "silent")
# --------------------------------------------cb--------------------------------------------
# number = input("Enter a number: ").strip()
# if not number:
#     print("No input")
# else:
#     number = int(number)
#     if number % 2 == 0:
#         print("Number is even")
#     else:
#         print("Number is odd")

# word = input("Enter a word: ").strip().casefold()
# if not word:
#     print("No input.")
# else:
#     count = 0
#     for i in word:
#         if i in "a,e,i,o,u":
#             count += 1
#     print(f"Number of vowels in the words : {count}")


# while True:
#     number = input("Enter a number: ").strip()
#     if not number:
#         print("No input")
#         continue

#     try:
#         number_float = float(number)
#         if not number_float.is_integer():
#             print("Please enter a whole number!")
#             continue
#         number = int(number_float)
#         prime(number)
#         break
#     except ValueError:
#         print("Please enter a valid number!")
# or
# while True:
#     number = input("Enter a number: ").strip()
#     if not number:
#         print("No input")
#         continue
#     try:
#         number_float = float(number)
#         if number_float.is_integer():
#             prime(number)
#             break
#         else:
#             print("Enter a whole number!")
#     except ValueError:
#         print("Enter a valid input.")

# numbers = [2, 4, 2, 6, 4, 8, 10, 8]
# unique = []
# for i in numbers:
#     if i in unique:
#         continue
#     else:
#         unique.append(i)
# print(unique)

# words = ["apple", "banana", "apple", "orange",
#          "banana", "apple"]

# count = dict.fromkeys(words, 0)
# for word in words:
#     count[word] += 1

# print(count)

# numbers = [12, 45, 23, 67, 45, 89, 34]
# numbers.sort()
# print(numbers[len(numbers)-2])

# students = {
#     "Aisha": 85,
#     "Rahul": 72,
#     "Sara": 91,
#     "Zoya": 64
# }
# print("Student names:", students.keys())
# highest = max(students.values())
# for name, marks in students.items():
#     if marks > 75:
#         print("Students who scored above 75: ", name, marks)
#     if marks == highest:
#         print("Student with highest marks:", name, marks)
# total = sum(students.values())
# average = total/len(students)
# print("Average marks:", average)
# - Display all student names.
# - Find the student with the highest marks.
# - Calculate the average marks.
# - Display students who scored above 75.

# employees = {
#     "IT": ["Aisha", "Rahul", "Zoya"],
#     "HR": ["Sara", "Ahmed"],
#     "Finance": ["Ali", "Fatima"]
# }
# 1. Display all departments.
# 2. Display all employees in the IT department.
# 3. Count the total number of employees across all departments.
# 4. Display each department with its employee count.
# Think about: How will you access each list inside the dictionary?

# 1. print("all departments: ", list(employees.keys()))
# for department in employees:
#     print(department)
# 2. print(employees["IT"])
# 3. print(len(employees["IT"])+len(employees["HR"])+len(employees["Finance"]))
# total = 0
# for emp_list in employees.values():
#     total += len(emp_list)
# print("Total employees: ", total)
# 4. for department, emp_list in employees.items():
#     print("Department:", department, "\nCount:", len(emp_list))

# products = [
#     {"name": "Laptop", "price": 50000, "stock": 5},
#     {"name": "Mouse", "price": 800, "stock": 0},
#     {"name": "Keyboard", "price": 1500, "stock": 8},
#     {"name": "Monitor", "price": 12000, "stock": 3}
# ]
# 1. Display products that are in stock.
# 2. Display products costing more than 5000.
# 3. Find the total number of available units.
# 4. Find the most expensive product.
# Think about: Why is a list of dictionaries useful here?

# 1. for product in products:
#     if product["stock"] > 0:
#         print("Products in stock: ", product["name"])
# 2.for product in products:
#     if product["price"] > 500:
#         print("Product costing more than 500 :", product["name"])
# 3. total = 0
# for stock in products:
#     total += stock["stock"]
# or
# total = sum(product["stock"] for product in products)
# print(total)
# --sample question largest = 0
# for product in products:
#     if product["stock"] > largest:
#         largest = product["stock"]
# 4. expensive = max(product["price"] for product in products)
# for product in products:
#     if product["price"] == expensive:
#         print("Most expensive product: ", product["name"])

# orders = [
#     {
#         "customer": "Aisha",
#         "items": [
#             {"name": "Pen", "qty": 2, "price": 10},
#             {"name": "Book", "qty": 3, "price": 50}
#         ]
#     },
#     {
#         "customer": "Rahul",
#         "items": [
#             {"name": "Bag", "qty": 1, "price": 500},
#             {"name": "Pen", "qty": 5, "price": 10}
#         ]
#     }
# ]
# Build two functions:
# Function 1: calculate_order_total(order)
# It should calculate the total cost of one customer's order.
# Function 2: calculate_all_orders(orders)
# It should calculate the combined cost of all orders.


# def calculate_order_total(order):
#     """Calculate the total cost of a customer's order."""
#     return sum(item["qty"] * item["price"] for item in order["items"])


# for order in orders:
#     print(order["customer"], "'s order :", calculate_order_total(order))


# def calculate_all_orders(order_list):
#     """Calculate the combined cost of all customer orders."""
#     return sum(calculate_order_total(order) for order in order_list)


# print("Total cost of all orders: ", calculate_all_orders(orders))

# question
# Your logic
# It should receive a list of product dictionaries and a maximum price.

# Return a new list containing only products whose price is less than or equal to max_price.

# Test it using the products from Challenge 2.

# Important: Don't modify the original list.
# products_list = [
#     {"name": "Laptop", "price": 50000, "stock": 5},
#     {"name": "Mouse", "price": 800, "stock": 0},
#     {"name": "Keyboard", "price": 1500, "stock": 8},
#     {"name": "Monitor", "price": 12000, "stock": 3}
# ]


# def filter_products(products, max_price):
#     """Return products whose price is less than or equal to max_price."""
#     new = []
#     for product in products:
#         if product["price"] <= max_price:
#             new.append(product)
#     return new


# print("List of products whose price is less than or equal to max price: ",
#       filter_products(products_list, 13000))
