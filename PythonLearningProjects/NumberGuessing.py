import random

def play():
    secret = random.randint(1,20)
    attempts = 0

    print("I'm thinking of a number between 1 and 20.")

    while True:
        try:
            guess = int(input("your guess: "))
        except ValueError:
            print("Numbers only!")
            continue
        attempts += 1

        if guess == secret:                                      
            print(f"Correct! You got it in {attempts} attempts.")
            break                                                
        elif attempts == 5:   
            print(f"You Lose! The secret number is {secret}")
            break
        elif guess < secret:
            print("Too low!")
        else:
            print("Too high!")

while True:
    play()
    again = input("Play again? (y/n): ")
    if again.lower() != "y":
        break
    
    