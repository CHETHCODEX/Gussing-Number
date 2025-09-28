import random
n=random.randint(1, 100)
print("Welcome to the number guessing game!")
print("I have selected a number between 1 and 100. Try to guess it!")
a=-1
guesses=0
while(a!=n):
    guesses += 1
    a=int(input("Guess the number: "))
    if a < n:
        print("Too low! Try again.")
    elif a > n:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You've guessed the number {n} in {guesses} attempts.")
