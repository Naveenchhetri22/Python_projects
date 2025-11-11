#Guess the number Game Project:

import random

def guess():
    print("Hello!,\n user let's play a guess a number game. \n you only have seven trial for guessing the correct number...")

    guessed_number=random.randrange(100)

    chances=7

    guess_counter=0

    while chances>guess_counter:
        your_guess=int(input("enter your guessed number from 1 to 100:\n"))
        guess_counter+=1

        if your_guess==guessed_number:
            print("congralutions correct number.")
            break
        elif chances<=guess_counter:
            print("nah! you lost all chances! please try again later...")

        elif your_guess>guessed_number:
            print("your guess is higher than game!....")

        elif your_guess<guessed_number:
            print("your guess is lower than game!....")

guess()