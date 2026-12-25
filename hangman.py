import random

# Five predefined words
WORDS = [
    "python",
    "computer",
    "database",
    "variable",
    "keyboard"
]


def play_game():
    secret_word = random.choice(WORDS)
    guessed_letters = []
    attempts_left = 6

    print("\n===== HANGMAN GAME =====")
    print("Guess the hidden word, one letter at a time!")

    while attempts_left > 0:

        display_word = " ".join(
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        )

        print("\nWord:", display_word)
        print("Attempts remaining:", attempts_left)

        if all(letter in guessed_letters for letter in secret_word):
            print("\nCongratulations! You guessed the word:", secret_word)
            return True

        guess = input("Enter one letter (or type 'quit' to exit): ").lower().strip()

        if guess == "":
            print("Empty input! Please type a letter.")
            continue

        if guess == "quit":
            print("\nYou left the game.")
            print("The correct word was:", secret_word)
            return False

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input! Enter only ONE alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another one.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            attempts_left -= 1

    print("\n===== GAME OVER =====")
    print("You ran out of attempts!")
    print("The correct word was:", secret_word)

    return False


def main():
    wins = 0
    games_played = 0

    while True:
        result = play_game()
        games_played += 1

        if result:
            wins += 1

        print("\n===== SCORE =====")
        print("Games played:", games_played)
        print("Games won:", wins)

        play_again = input(
            "\nDo you want to play again? (yes/no): "
        ).lower().strip()

        if play_again not in ["yes", "y"]:
            print("\nThank you for playing!")
            print(
                "Final score:",
                wins,
                "wins out of",
                games_played,
                "games."
            )
            break


if __name__ == "__main__":
    main()