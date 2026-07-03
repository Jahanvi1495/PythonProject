# enemies=1
#
# def increase_enemies(enemy):
#     print(enemy)
    # return enemy+1
# #
# increase_enemies(enemies)
# print(enemies)

import random

number=(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100)
print("welcome to the number guessing game!")
print("i am thinking of a number between 1 to 100")
computer_choice=random.choice(number)
level=input("choose the difficulty level,'easy' or 'hard'\n")

if level == "easy":
    attempts=10
    print("you have 10 attempts to guess the number\n")
    guess=input("guess the number\n")
    if guess == computer_choice:
         print(f"you got it! the answer is {guess}")
    elif guess != computer_choice:
        attempts-=1
        print(f"you have {attempts} attempts to guess the number\n")





