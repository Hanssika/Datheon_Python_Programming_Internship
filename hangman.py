"""Task 1: Console Hangman."""
import random

WORDS = ["python", "variable", "function", "keyboard", "internet", "developer"]

# One drawing for each number of wrong guesses (0 to 6)
PARTS = [("", "", ""), ("O", "", ""), ("O", " |", ""), ("O", "/|", ""),
         ("O", "/|\\", ""), ("O", "/|\\", "/"), ("O", "/|\\", "/ \\")]


def draw(wrong):
    head, body, legs = PARTS[wrong]
    print(f"  +---+\n  |   |\n  |   {head}\n  |  {body}\n  |  {legs}\n=====")


def play():
    word = random.choice(WORDS)
    guessed = set()  # a set stores each letter only once
    wrong = 0

    while wrong < 6:
        draw(wrong)
        shown = " ".join(c if c in guessed else "_" for c in word)
        print("Word:", shown)
        print("Guessed:", ", ".join(sorted(guessed)) or "none")
        print("Attempts left:", 6 - wrong)

        letter = input("Guess a letter: ").strip().lower()
        if len(letter) != 1 or not letter.isalpha():
            print("Please enter a single letter.")
            continue
        if letter in guessed:
            print("Already guessed. No penalty.")
            continue

        guessed.add(letter)
        if letter not in word:
            wrong += 1
            print("Wrong!")
        elif set(word) <= guessed:  # every letter has been found
            print("You won! The word was", word)
            return

    draw(wrong)
    print("Game over. The word was", word)


if __name__ == "__main__":
    play()
