import random

words = [
    "python",
    "developer",
    "computer",
    "internship",
    "programming"
]

score = 0

while True:
    word = random.choice(words)

    guessed = ["_"] * len(word)
    attempts = 6

    print("\n=== HANGMAN GAME ===")

    while attempts > 0 and "_" in guessed:

        print("Word:", " ".join(guessed))
        print("Attempts Left:", attempts)

        letter = input("Guess a letter: ").lower()

        if letter in word:

            for i in range(len(word)):
                if word[i] == letter:
                    guessed[i] = letter

        else:
            attempts -= 1
            print("Wrong Guess!")

    if "_" not in guessed:
        print("You Won!")
        score += 10
    else:
        print("You Lost!")
        print("Word was:", word)

    print("Current Score:", score)

    play_again = input("Play Again? (yes/no): ")

    if play_again.lower() != "yes":
        break

print("Final Score:", score)