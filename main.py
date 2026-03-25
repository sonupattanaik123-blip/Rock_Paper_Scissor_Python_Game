import random
'''
1 is for Rock
-1 is for Paper 
0 is for Scissor

'''
computer= random.choice([1,-1,0])
youstr= input("Enter your choice :")
youDict ={"r":1, "p":-1, "s":0}
reversedict ={1:"Rock", -1:"Paper", 0:"Scissor"}
you= youDict[youstr]

'''
if computer ==-1 and you ==1: -2
        print("You lose!")

    elif computer ==-1 and you ==0: -1
        print("You win!")

    elif computer ==1 and you ==-1: 2
        print("You win!")

    elif computer ==1 and you ==0: 1
        print("You lose!")

    elif computer ==0 and you ==-1: 1
        print("You lose!")

    elif computer ==0 and you ==1: -1
        print("You win!")
    
        logic in this programe is the computer - you
        to short in program

'''
# By now we have 2 numbers variable you and computer

print(f"You chose {reversedict[you]}\nComputer chose {reversedict[computer]}")


if computer == you:
    print("it's a draw!")
else:
    if (computer-you== -1 ) or (computer-you== 2 ):
        print("You win")
    else:
        print("You lose")