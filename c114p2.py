import random
while True:
    user=input("enter rock paper  or scissor:")
    act=["rock","paper","scissor"]
    comp=random.choice(act)
    if user==comp:
        print("both chose",user,"its a tie")

    elif user=="rock":
        if comp=="paper":
            print("paper covers rock,you loose")
        else:
            print("rock smashes sissor.you win")
    
    elif user=="paper":
        if comp=="rock":
            print("paper covers rock,you win")
        else:
            print("sissor cuts paper. you loose.")

    elif user=="scissor":
        if comp=="paper":
            print("scissor cuts paper,you win")
        else:
            print("rock smashes sissor.you loose")

    play=input("do you want to play again? (y/n)")
    if play != "y":
        break



