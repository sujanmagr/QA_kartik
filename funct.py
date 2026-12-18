#Python functions
'''
Types
1. built in functions
2. User define function
'''
#Built in functions

# print("Hello world")
# name=input("Enter your name: ")
# numbers=[1, 2, 3, 4,5]
# print(type(name))
# print(len(numbers))
# print(max(numbers))
# print(min(numbers))


#User Defined Functions
'''
#Syntax:
def function_name():
    statements


#Call the function
function_name()
'''

# def greet():
#     print("Hello, Good afternoon")
#     print("Hello, Good morning")
#     print("Hello, Good evening")

# greet()
# greet()
# greet()
# greet()


#Function with parameter
def greet(name):
    print("Hello, Good afternoon", name)
    print("Hello, Good morning", name)
    print("Hello, Good evening", name)

greet("Sachin")
greet("Ram")
greet("Shyam")

