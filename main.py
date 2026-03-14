import random

print("""Welcome to the Number Guessing Game!
I'm thinking of a number between 1 and 100.
You have 5 chances to guess the correct number.
      
Please select the difficulty level:
1. Easy (10 chances)
2. Medium (5 chances)
3. Hard (3 chances)""")

difficulty = input("Enter your choice: ")

if difficulty == "1":
    chances = 10
    difficulty = "Easy"
elif difficulty == "2":
    chances = 5
    difficulty = "Medium"
elif difficulty == "3":
    chances = 3
    difficulty = "Hard"

print(f"""Great! You have selected the {difficulty} difficulty level.
Let's start the game!""")

answer = random.randint(1,101)
attempts = 0

while attempts < chances:
    user_guess = int(input("Enter your guess: "))
    attempts += 1
    if user_guess == answer:
        print(f"Congratulations! You guessed the correct number in {attempts} attempts.")
        break
    if user_guess != answer:
        if user_guess > answer:
            print(f"Incorrect! The number is less than {user_guess}.")
        if user_guess < answer:
            print(f"Incorrect! The number is greater than {user_guess}.")
else:
    print(f"Game Over! The answer was {answer}!")

