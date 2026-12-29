import random

#Chose a random number from 1 to 100
secret = random.randint(1, 100)
attempts = 0 


#Tells user to guess a number from 1 to 100
print("I'm thinking of a number from 1 to 100.")
while True:
    guess = int(input("Your guess: "))
    attempts += 1


#Determines if users number is too high or low from the secret number
    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")

#Tells user they got it correct and how many tries it took
    else:
        print(f"Correct! You guessed the number in {attempts} tries!")
        break