# x = 15
# y = 4
# e = "Artem"
# print('x + y = ', x + y)
# print('x - y = ', x - y)
# print('x * y = ', x * y)
# print('x / y = ', x / y)
# print('x % y = ', x % y)
# print('x // y =', x // y)
# print('x ** y =', x ** y)

# print(1,2,3,4,sep='*')

# print(type(e))

# name = 'Artem'
# age = '21'
# location = 'Donbass'

# user1 = [name, age, location]
# print(user1)
# print(type(user1))

# l = []

# print(len(l))

# if l:
#     print("True")
# else: 
#     print("False")

# print(bool(0), bool(3.12159), bool(-3), bool(1.0+1j))

# p, q, r = 10, 20, 30
# print(p, q, r)

# s = "Hello"
# print(id(s))
# s += " world"
# print(id(s))

# s = {1, 1, 2, 2, 3, 3 , 4, 1, 2 ,4}
# print(s);

# print("John" > "Jhon")
# print("Emma" < "Emm")

# str1 = "Welcome"
# print(str*2)

# number = 10
# result = number + 1
# print(result)

# base = 5
# side = 53

# area = 1 / 2 * base * side
# result = f"{area:.2f}"

# print(result)

# R = 25
# r = 5

# PI = 3.14
# V = 4 / 3 * PI * (R ** 3 - r ** 3)
# result = f"{V:.2f}"
# print(result)

# number = 1723

# a = number // 1000
# b = (number // 100) % 10
# c = (number // 10) % 10
# d = number % 10
# product = a * b * c * d

# reversed_number = d * 1000 + c * 100 + b * 10 + a 

# dict = [d, c, b, a]
# # dict.sort()
# sorted_number = dict[0] * 1000 + dict[1] * 100 + dict[2] * 10 + dict[3]

# print(product)
# print(reversed_number)
# print(sorted_number)

# python_philosophy = """Beautiful is better than ugly.
# Explicit is better than implicit.
# Simple is better than complex.
# Complex is better than complicated.
# Flat is better than nested.
# Sparse is better than dense.
# Readability counts.
# Special cases aren't special enough to break the rules.
# Although practicality beats purity.
# Errors should never pass silently.
# Unless explicitly silenced.
# In the face of ambiguity, refuse the temptation to guess.
# There should be one-- and preferably only one --obvious way to do it.
# Although that way may not be obvious at first unless you're Dutch.
# Now is better than never.
# Although never is often better than *right* now.
# If the implementation is hard to explain, it's a bad idea.
# If the implementation is easy to explain, it may be a good idea.
# Namespaces are one honking great idea -- let's do more of those!"""
# better_count = python_philosophy.find("better")
# print(better_count)
# never_count = python_philosophy.find("never")
# print(never_count)
# is_count = python_philosophy.find("is")
# print(is_count)
# zen_upper = python_philosophy.upper()
# print(zen_upper)
# zen_replace = python_philosophy.replace('i', '&')
# print(zen_replace)

# a = 5
# b = 9
# a, b = b, a
# print("a: ", a)
# print("b: ", b)

# is_admin = False
# is_user = True 
# result = is_admin = is_user
# print(result)


# a = -300
# b = -300

# print(a is b)
# print(id(a))
# print(id(b))

# d1 = [1, 2, 3, 4, 5]
# d2 = d1
# d3 = [5, 4 ,3 ,2, 1]

# print("d1 is d2: ", d1 is d2)
# print("d2 is d1: ", d2 is d1)
# print("d2 is d3: ", d2 is d3)
# print("d1 == d2: ", d1 == d2)
# print("d2 == d3: ", d2 == d3)

# x = 100
# y = 50
# print(x and y)

# x = 0
# while (x < 100):
#   x+=2
# print(x)

# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#     print(x)

# t = 5435
# print(5435 % 1000)
# print(5435 % 100)
# print(5435 % 10)
# print(5435 % 1)
# print("----------------")
# print(5435 // 1000)
# print((5435 // 100) % 10) 
# print((5435 // 10) % 10) 
# print((5435 // 1) % 10) 

# t = 54
# print((t // 10) % 10)
# print((t // 1) % 10)

# n = 12345

# if 0 < n < 100:
#     a = ((n // 10) % 10) + ((n // 1) % 10)
#     print(result = round(a / 2))
# elif 100 >= n < 1000:
#     a = ((n // 100) % 10) + ((n // 10) % 10) + ((n // 1) % 10) 
#     print(result = round(a / 3))
# elif 1000 >= n < 10000:
#     a = ((n // 1000) % 10) + ((n // 100) % 10) + ((n // 10) % 10) + ((n // 1) % 10) 
#     print(result = round(a / 4))
# elif 10000 >= n < 100000:
#     a = ((n // 10000) % 10) + ((n // 1000) % 10) + ((n // 100) % 10) + ((n // 10) % 10) + ((n // 1) % 10) 
#     print(result = round(a / 5))
    
# dec = 567

# t = (567 // 2) % 2
# print(t)

# list_int = [12, 3, 45, 120]
# print(list_int)
# for x in list_int:
#     temp = float(x)
#     print(temp)

# def test_demo(first_var, *args, **kwargs):
#     print("First_var: ", first_var)
#     print("First_var: ", args)
#     print("First_var: ", kwargs)

# test_demo(8, 3, 4, 5, 6, first = 9, second = 10)

# """Task 1"""
# def large_num(x, y):
#     """The `large_num` function takes two arguments, then prints them, 
#                  and next compares them using a condition"""
#     print(x, y)
#     if x > y:
#         print("Large: ", x)
#     elif x < y:
#         print("Large: ", y)
# large_num(5, 7)

# """Task 2"""
# """ The area_rectangle function takes two arguments, then calculates and returns the area of a rectangle.
#     The area_triangle function takes two arguments, then calculates and returns the area of a triangle.
#     The area_circle function takes two arguments, then calculates and returns the area of a circle.
#     The program takes a figure name from the user, then calls the corresponding function and prints the result.
# """
# def area_rectangle(a, b):
#     return a * b
# def area_triangle(a, b):
#     return (a * b) / 2
# def area_circle(r, p):
#     return p * r ** 2

# user = input()
# if user == "rectangle":
#     print(area_rectangle(3, 4))
# elif user == "triangle":
#     print(area_triangle(5, 6))
# elif user == "circle":
#     print(area_triangle(5, 3.14))
# else:
#     print("Incorrect your message")

# """Task 3"""
# """ The str_inp function takes a string as an argument, then counts how many times each character appears in the string
#     and returns the result as a dictionary.
#     The program takes a string from the user,
#     then calls the str_inp function and prints the dictionary.
# """
# def str_inp(var):
#     d = {}
#     for char in var:
#         if char in d:
#             d[char] += 1
#         else:
#             d[char] = 1
#     return d

# user = print(str_inp(input()))

# num1 = 7
# num2 = 4
# num3 = 73

# if num1 <= num2 <= num3:
#     print(num1, num2, num3)
# elif num2 <= num1 <= num3:
#     print(num2, num1, num3)
# elif num3 <= num2 <= num1:
#     print(num3, num2, num1)
# else: 
#     print("Wrong number")

# def say_greeting(name):
#     return f"Hello, {name}"

# if __name__ == "__main__":
#     print(say_greeting("world!"))

# FREEZING_POINT = None
# BOILING_POINT = None
# def print_water_state(temperature):
#       if temperature <= FREEZING_POINT:
#              print("Solid")
#       elif FREEZING_POINT < temperature < BOILING_POINT:
#              print("Liquid")
#       else:
#              print("Gas")

# password = input("Enter password: ")
# has_lower = any("a"<= char <= "z" for char in password)
# has_upper = any("A"<= char <= "Z" for char in password)
# has_digit = any("0" <= char <= "9" for char in password)
# has_special = any(char in "$#@" for char in password)
# correct_length = 6 <= len(password) <= 16

# if has_lower and has_upper and has_digit and has_special and correct_length:
#     print("Valid password")
# else:
#     print("Invalid password")

from math import pi, pow
def area_restangle(a, b):
    return a * b
def area_triangle(a, b):
    return 0,5 * a * b
def area_circle(r):
    return pi * pow(r, 2)
