#generate a random number
#loop
#ask user to make a guess
#if not valid number 
#print an error
#if number < guess 
#print too low
#if number> guess
#print too high 
#else 
#print well done


import random 

number_to_guess = random.randint(1,100)

while True:
    try:
        guess = int(input("Guess a number from 1-100:"))
        if guess < number_to_guess:
            print("Too low!")
        elif guess > number_to_guess:
            print("Too high!")
        else:
            print("Congratulations!!! You guessed it <3333")
            break
    except ValueError:
        print("please enter a valid number :)")

