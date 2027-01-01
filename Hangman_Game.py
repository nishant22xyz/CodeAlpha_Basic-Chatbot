
# Hangman Game

import random

# List of 5 words
words = ["apple", "mango", "python", "hello", "school"]

# Select a random word
word = random.choice(words)

guessed = ""
attempts = 6

print("Welcome to Hangman Game!")

# Game loop
while attempts > 0:

    # Display guessed and hidden letters
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_"

    print("\nWord:", display)
    print("Attempts left:", attempts)

    # Check winning condition
    if display == word:
        print("Congratulations! You won!")
        break

    # Take input
    guess = input("Guess a letter: ").lower()

    # Check the guess
    if guess in word:
        print("Correct guess!")
        guessed += guess

    else:
        print("Wrong guess!")
        attempts -= 1

# Losing condition
if attempts == 0:
    print("You lost!")
    print("The word was:", word)
