import random

words = ["python", "program", "hangman", "developer", "alpha","programmer"]
word = random.choice(words)
guessed = ["_"] * len(word)
attempts = 6
used_letters = []

print("=== Hangman Game ===")

while attempts > 0 and "_" in guessed:
    print("\nWord:", " ".join(guessed))
    print("Attempts left:", attempts)
    print("Used letters:", used_letters)

    letter = input("Guess a letter: ").lower()

    if letter in used_letters:
        print("You already guessed that letter!")
        continue

    used_letters.append(letter)

    if letter in word:
        for i, ch in enumerate(word):
            if ch == letter:
                guessed[i] = letter
        print("Correct!")
    else:
        attempts -= 1
        print("Wrong guess!")

if "_" not in guessed:
    print("\n🎉 You won! The word was:", word)
else:
    print("\n❌ You lost! The word was:", word)
print("=== Hangman Game Over ===")