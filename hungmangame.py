import random

words = ["python", "coding", "alpha", "keyboard", "logic"]
secret_word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("=== Welcome to Hangman Game ===")
print(f"You have {max_attempts} incorrect guesses allowed.")

while incorrect_guesses < max_attempts:
    # Build current display word
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word.strip())
    print("Guessed letters:", ", ".join(guessed_letters) if guessed_letters else "None")
    print(f"Remaining attempts: {max_attempts - incorrect_guesses}")

    # Check win condition
    if "_" not in display_word:
        print(f"\nCongratulations! You guessed the word: {secret_word}")
        break

    guess = input("Enter a single letter: ").lower().strip()

    # Basic input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a valid single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter. Try another one.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print(f"Good job! '{guess}' is in the word.")
    else:
        incorrect_guesses += 1
        print(f"Sorry, '{guess}' is not in the word.")

else:
    print(f"\nGame Over! Out of attempts. The word was: {secret_word}")
