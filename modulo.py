#number_to_check=int(input("whats is the number you want to check? "))
#if number_to_check % 2 == 0:
    #print("even")
#else:
    #print("odd")



#print (number_to_check%2)


weight = 100
height = 1.85

bmi = weight / (height ** 2)

if bmi<18.5:
    print("underweight")
elif bmi==18.5:
    print("normal weight")
else:
    print("overweight")