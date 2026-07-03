import random
from practice import data,logo,vs



def formate(account):
    account_name=account['name']
    account_description=account['description']
    account_country=account['country']
    return f"{account_name}, a {account_description} from {account_country}"

def check_guess(user_guess,follow_a,follow_b):

    if follow_a>follow_b:
        return user_guess=="a"
    else:
        return user_guess== "b"



account_b = random.choice(data)
print(logo)
score=0
game_continue = True

while game_continue:
    account_a=account_b
    account_b=random.choice(data)
    if account_a == account_b:
        account_a=random.choice(data)

    print(f"compare A: {formate(account_a)}")
    print(vs)
    print(f"against B: {formate(account_b)}")

    guess= input("Guess the account with more followers, type 'A' for option A and type 'B' for option B: ").lower()

    follow_account_a=account_a['follower_count']
    follow_account_b=account_b['follower_count']
    correct=check_guess(guess,follow_account_a,follow_account_b)

    if correct:
        score+=1
        print(f"You got it right, your score is {score}")
    else:
        print(f"Sorry you're ans is incorrect, your final score is {score}")
        game_continue=False


