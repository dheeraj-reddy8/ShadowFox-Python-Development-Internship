import random

# Words and Hints
words = {
    "PYTHON": "Programming Language",
    "COMPUTER": "Electronic Device",
    "KEYBOARD": "Used for Typing",
    "INTERNET": "Global Network",
    "DEVELOPER": "Person Who Writes Code"
}

# Hangman Stages
hangman = [
    """
     -----
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
]

def play_game():

    word = random.choice(list(words.keys()))
    hint = words[word]

    guessed_letters = []
    wrong_guesses = 0
    max_attempts = 6

    print("\n========== HANGMAN GAME ==========")
    print("Hint:", hint)

    while True:

        print(hangman[wrong_guesses])

        display_word = ""

        for letter in word:
            if letter.lower() in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word)
        print("Remaining Attempts:", max_attempts - wrong_guesses)

        # Win Condition
        if all(letter.lower() in guessed_letters for letter in word):
            print("\n🎉 Congratulations! You Won!")
            print("The word was:", word)
            break

        # Loss Condition
        if wrong_guesses == max_attempts:
            print("\n💀 Game Over!")
            print("The word was:", word)
            break

        guess = input("\nEnter a letter: ").strip()

        # Input Validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter.")
            continue

        guess = guess.lower()

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word.lower():
            print("✅ Correct Guess!")
        else:
            print("❌ Wrong Guess!")
            wrong_guesses += 1


# Main Program
while True:

    play_game()

    choice = input(
        "\nDo you want to play again? (YES/NO or Yes/No or yes/no or S/N or s/n): "
    ).strip().lower()

    if choice in ["YES", "Yes","yes","S","s"]:
        continue

    elif choice in ["NO","No","no","N", "n"]:
        print("\nThank you for playing!")
        break

    else:
        print("\nInvalid input. Exiting game.")
        break