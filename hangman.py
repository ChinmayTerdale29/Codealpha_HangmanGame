import random

words = ["python", "computer", "network", "security", "program"]
word = random.choice(words)
guessed = []
wrong = 0

print("Welcome to Hangman!")

while wrong < 6:
    # show the word, hiding letters not yet guessed
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_"
    print("\nWord:", " ".join(display))

    if display == word:
        print("You win!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
    elif guess in guessed:
        print("You already guessed that.")
    else:
        guessed.append(guess)
        if guess in word:
            print("Correct!")
        else:
            wrong += 1
            print("Wrong! Chances left:", 6 - wrong)

if wrong == 6:
    print("\nYou lose! The word was:", word)