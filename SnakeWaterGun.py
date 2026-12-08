import random

computer = random.choice([-1, 0, 1])
youstr = input("Enter You choice:  ")
youDict = {"snake": 1, "water": -1, "gun": 0}
reverseDict = {1: "snake", -1:"water", 0: "gun"}

you = youDict[youstr]

print(f"You Choose {reverseDict[you]}\nComputer Choose {reverseDict[computer]}")

if(computer == you):
    print("Its a Draw...")

else:
    if(computer == -1 and you == 1):
        print("You Win!")    

    elif(computer == -1 and you == 0):
        print("You Lose!")
        
    elif(computer == 1 and you == -1):
        print("You Lose!")

    elif(computer == -1 and you == 0):
        print("You Win!")

    elif(computer == 0 and you == -1):
        print("You Win!")    

    elif(computer == 0 and you == 1):
        print("You Lose!")

    else:
        print("Something went Wrong")                                