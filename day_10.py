# def is_leap_year(year):
#     if year % 4 == 0:
#         if year % 100 == 0:
#             if year % 400 == 0:
#                 return True
#             else:
#                 return False
#         else:
#             return True
#     else:
#         return False
#
# print(is_leap_year(2028))
from operator import truediv


def add(n1,n2):
    return n1+n2
def subtract(n1,n2):
    return n1-n2
def multiply(n1,n2):
    return n1*n2
def divide(n1,n2):
    return n1/n2

calculater={
    "+" :add,
    "-" :subtract,
    "*":multiply,
    "/":divide,
}
num1 = float(input("what is the first number?"))

