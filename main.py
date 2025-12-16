import random
 #This code  is where the computer guesses the number
def user_guess_game():
    print("--------------USER GUESSING MODE--------------")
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
                print(f"\n -----------Congratulations! You guessed the number {attempts} attempts.---------------")
            
        except ValueError:
            print("invalid input. Please enter a number between 1 and 100.")

def computer_guess_game():
    print("--------------COMPUTER GUESSING MODE--------------")
    print("\n Think of a Random Number from 1 to 100")
    print("I will try to guess it in 7 tries or less")
    

 ## Narrowing the range based on digits
    while True:
        try: 
           digits = int(input("How many digits does your number have? (1, 2, or 3)")) 
           if digits in (1, 2, 3):
              break
           print("Please enter (1, 2, or 3).")           
        except ValueError:
            print("Invalid input. Please enter 1, 2, or 3.")

    #Set the range based on digits:
    low = 1
    high = 100

    if digits == 1:
        low = 1
        high = 9
    elif digits == 2:
        low = 10
        high = 99
    elif digits == 3:
        print("Hurray! Your number must be 100.")
        return # Exit the game
    print(f"\nOkay i know your number is between {low} and {high}.")
    print("Let's use a binary search now...\n")
    #Binary Search Loop
    attempts = 0
    while low<=high:
        attempts += 1
 
        #Calculate middle point
        guess = (low + high) // 2
        print("My guess is: ", guess)
        #Get user feedback
        feedback = input("Is your number (H)igher, (L)ower, or (c)orrect?:")
        feedback = feedback.lower()
        if feedback == 'c':
            print(f"\n -------------Hooray!I guessed the number in {attempts} attempts-----------------")
            break
        elif feedback == 'h':
            #If the number is higher, the new low is one abve he guess
            low = guess+ 1
        elif feedback == 'l':
            #If the number is lower, the new high is one below the guess
            high = guess- 1
        else:
            print("Please type (H), (L), or (C).")

if __name__ == "__main__":## Run the game
    ## Main Menu
    print("Welcome to the Number Guessing Game!")
    while True:
        print("\n Choose a mode:")
        print("1. User Guessing Mode")
        print("2. Computer Guessing Mode")
        choice = input("Enter your choice (1 or 2): ")# Get user choice
        if choice == "1":
            user_guess_game()
        elif choice == "2":
            computer_guess_game()
        else:
            print("Invalid choice. Please enter 1 or 2.")