import random

# List of words
words = [
    "python",
    "computer",
    "programming",
    "keyboard",
    "internet",
    "developer",
    "science",
    "laptop",
    "network",
    "artificial"
]

# Select a random word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of attempts
attempts = 6

print("=" * 50)
print("      WELCOME TO THE HANGMAN GAME")
print("=" * 50)

while attempts > 0:

    # Display guessed word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if user has guessed the word
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word:", secret_word)
        break

    # Take user input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in secret_word:
        print("✅ Correct Guess!")
    else:
        attempts -= 1
        print("❌ Wrong Guess!")
        print("Attempts Left:", attempts)

# If attempts become zero
if attempts == 0:
    print("\n💀 Game Over!")
    print("The correct word was:", secret_word)