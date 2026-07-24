'''
1 for snake 
-1 for water 
0 for gun
'''
import random
computer=random.choice([-1,1,0])
youstr = input("Emter you choise: ")
youDict= {"s":1, "g":0, "w":-1 }
reverseDict={1:"Snake",-1:"Water",0:"Gun"}

you= youDict[youstr]

print(f"your choice {reverseDict[you]}\nComputer choice {reverseDict[computer]}")

if (computer==you):
    print("Its a drow")
else:

    if (computer ==-1 and you==1):
        print("You win !")
    elif (computer ==-1 and you==0):
        print("you lose !")
    elif (computer ==1 and you==-1):
        print("you win !")
    elif (computer ==1 and you==0):
        print("you win !")
    elif (computer ==0 and you==1):
        print("you lose !")
    elif (computer ==0 and you==-1):
        print("you lose !")
    else:
        print("something are wrong statement ")
