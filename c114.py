print("welcome to our game! \n in this we will be generating a random number and you will have to guess it. ")
import random
num=random.randint(10,20)
while True:
    guess=int(input("Enter your guess here : \n"))
    if guess==num:
        print("congrats you won the number really was!",num)
        break
    else:
        print("your answer is not right. try again")
        