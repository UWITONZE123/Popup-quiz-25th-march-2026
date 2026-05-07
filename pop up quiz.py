# Number=float(input("enter any number"))
# if Number < 0:
#     print("This number is negatice")
# elif Number > 0:
#     print("This number is positive")
# elif Number == 0:
#     print("This number is zero")

# age=int(input("enter your age"))
# if age < 13:
#     print("child")
# elif 13 <= age <=19:
#     print("teenager")
# elif age>19:
#     print("adult")

# day=input("enter any number of your choice")
# match day:
#     case "1":
#         print("monday")
#     case "2":
#         print("tuesday")
#     case "3":
#         print("wednesday")
#     case "4":
#         print("thursday")
#     case "5":
#         print("friday")
#     case "6":
#         print("saturday")
#     case "7":
#         print("sunday")
#     case _:
#         print("try again")

# def square(num):
#     import math 
#     num=float(input("enter any number"))
#     print(math.sqrt(num))
# square("num")

def check_even(num):

    if num % 2 ==0:
        print("even")
    else :
        print("odd")
num = int(input("enter any number"))
check_even(num)

