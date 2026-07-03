import random
game_over= True
while game_over:
    game_elements=("rock","paper","scissors")
    user_choice=int(input("what is your choice? type 0 for rock ,1 for paper ,2 for scissors. "))
    if user_choice>=0 and user_choice<=2:

        print(game_elements[user_choice])

    computer_choice=random.randint(0,2)
    print(game_elements[computer_choice])

    if user_choice>=3 or user_choice<0:
        print("invalid number")

    elif user_choice==0 and computer_choice==1:
        print("you win")
    elif user_choice==1 and computer_choice==2:
        print("you lose")
        game_over= False
    elif user_choice==2 and computer_choice==0:
        print("you win")
    elif user_choice==2 and computer_choice==1:
        print("you win")
    elif user_choice==0 and computer_choice==2:
        print("you win")
    elif user_choice==computer_choice:
        print("its a draw")
    else:
        print("you lose")
        game_over= False

