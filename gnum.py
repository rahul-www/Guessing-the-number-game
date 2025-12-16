def guess_the_number():
    print("Think of a Random Number from 1 to 100")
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
            print(f"Hooray!I guessed the number in {attempts} attempts")
            break
        elif feedback == 'h':
            #If the number is higher, the new low is one abve he guess
            low = guess+ 1
        elif feedback == 'l':
            #If the number is lower, the new high is one below the guess
            high = guess- 1
        else:
            print("Please type (H), (L), or (C).")

#Run the game
guess_the_number()            

          
