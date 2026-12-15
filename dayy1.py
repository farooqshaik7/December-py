# if False:
#     print("conditional was True")


# language = 'java'

# if language == 'pyhton':
#     print("yes true")
# elif language == 'java':
#     print('condition is true')
# else:
#     print('not present')



# user = 'Admin'
# logged_in = True

# if user == 'Admin' and logged_in:
#     print('Admin page')
# else:
#     print('bad credit')

# a = [1,2,3]
# b = [1,2,3]

# print(a == b)
# print(a is b)
# print(id(a))
# print(id(b))

# c = [4,5,6]
# d = c 
# print(id(c))
# print(id(d))
# print(c is d)



















# nums = [1, 2, 3, 4, 5]

# for num in nums:
#     if num == 3:
#         print('found')
#         break
#     print(num)

# #

# num1 = [1,2,3,4,5]

# for num in num1:
#     for letter in 'abc':
#         print(num, letter)

# #

# for i in range(10):
#     print(i, end = ", ")

# #

# x = 0
# while x < 10:
#     if x == 5:
#         break
#     print(x)
#     x += 1

# for i in range(1, 301):
#     print(i)















          # FUNCTIONS #


# def hello_func():
#     return 'Hello Function'   

# print(hello_func())

# #

# def hello_funct(greeting):
#     return '{} Function.'.format(greeting)
# print(hello_funct('Hi'))


# #

# def hello_functi(greeting, name = 'You'):
#     return '{}, {}'.format(greeting, name)

# print(hello_functi('hi', name = 'corey'))

# #

# def student_info(*args, **kwargs):
#     print(args)
#     print(kwargs)

# student_info('Math', 'Art', name = 'John', age= 22)

# #

# def students_info(*args, **kwargs):
#     print(args)
#     print(kwargs)

# courses = ['math', 'Art']
# info = {'name': 'john', 'age': 20}

# students_info(*courses, **info)

# 

# month_days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

# def is_leap(year):
#     return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


# def days_in_month(year, month):
#     if not 1 <= month <= 12:
#         return 'Invalid month'
#     if month == 2 and is_leap(year):
#         return 29
#     return month_days[month]

# print(is_leap(2017))

# print(days_in_month(2002, 11))













                    # MODULES #


print("Imported dayy1...")

test = 'Test string'

def find_index(to_search, target):
    for i, value in enumerate(to_search):
        if value ==  target:
            return i

    return -1
