
import random

words = ["apple", "mango", "python", "chair", "water"]
secret_word = random.choice(words)


print("Welcome to Hangman Game!")
print("Guess the word!")
print("You have 6 incorrect guesses.")

guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

while incorrect_guesses < max_attempts:

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"

    print("Word:", display_word)
    print("Incorrect guesses:", incorrect_guesses)
    print("Remaining attempts:", max_attempts - incorrect_guesses)

    if "_" not in display_word:
        print("\nCongratulations! You guessed the word!")
        break

if incorrect_guesses == max_attempts:
    print("\nGame Over! You lost.")
    print("The correct word was:", secret_word)
    print("Better luck next time!")

print("\nThank you for playing Hangman!")
