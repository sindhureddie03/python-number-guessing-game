import random 
print("🎮Lets play a number guessing game!🎮")
print("I have selected a number between 1 and 10")
print("Can you guess what it is?")

number = random.randint(1,10)
while True:
    guess = int(input("Enter the number: "))
    if number == guess:
        print("🎉 Congratulations! You guessed it right!")
    elif guess > number:
        print("Too high! Try again.")
    else:
        print("Too low! Try again.")



