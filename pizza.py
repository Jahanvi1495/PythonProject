
pepperoni=input("do you want pepperoni on your pizza? Y or N")
extra_cheese = input("do you want extra cheese? Y or N")
bill=0
if size =="S":
    bill=15
    if extra_cheese=="Y":
        bill+=1

    else:
        bill=bill

    if pepperoni=="Y":
        bill+=2
    else :
       bill=bill
    print(f"your bill is{bill}")

if size =="L":
    bill=25
    if extra_cheese=="Y":
        bill+=1
    else:
        bill = bill
    if pepperoni == "Y":
        bill+=3
    else:
        bill = bill
    print(f"your bill is{bill}")
if size =="M":
    bill=20
    if extra_cheese == "Y":
        bill += 1
    else:
        bill = bill
    if pepperoni == "Y":
        bill += 3
    else:
        bill = bill
    print(f"your bill is{bill}")
