#This code  is where the computer guesses the number
import random

def computer_picks_number():
    # Computer picks a random number between 1 and 100
    secret_number = random.randint(1, 100)
    guess = 0
    attempts = 0
    print("I have picked a random number between 1 and 100.")
#The main game loop which loops until the user guesses the number
    while guess != secret_number:
        try:
            #Gets the guess fro user
            guess = int(input("Take a guess: "))
            attempts += 1
            
            if guess < secret_number:
                print("Your guess is too low. Try again:")
            elif guess > secret_number:
                print("Your guess is too high. Try again:")
            else:
                print(f"Congratulations! You guessed the number {attempts} attempts.")
            
        except ValueError:
            print("invalid input. Please enter a number between 1 and 100.")

#Run the game
computer_picks_number()            


