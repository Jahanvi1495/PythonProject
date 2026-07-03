print("welcome to the rollercoster ride game")
name=input("whats your name?")
print("hello "+ name)
height= int(input("whats your height? "))
age = int(input("whats your age? "))
bill=0
if height>120:
    print("congratulations, you can ride the rollercoster..")
    photo= input("whats your photo?")
    if age<12:
        bill=5
        print("your total ticket amount is $5. ")
    elif age<=18:
        bill=7
        print("your total ticket amount is $7. ")
    else:
        bill=12
        print("your total ticket amount is $12. ")

    if photo=="yes":
        bill=bill+3
        print(f"your final bill is: {bill}")
    else:
        bill=bill
        print(f"your final bill is: {bill}")

else:
    print("sorry, you need to grow your height to ride the rollercoster")
