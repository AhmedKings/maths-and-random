import random

number=random.randint(35,46)
while True:
    guess=int(input("you have to ty to guess the number between 35 and 46 good luck!!"))
    if guess==number:
        print("you have guessed the number YOU HAVE WON!!!!!!!!!!!!")
        break
    else:
        print("try again you got it wrong😟")