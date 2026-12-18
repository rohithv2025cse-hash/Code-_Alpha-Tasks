import random
words = ["argentina", "ferrari", "school", "flower","chair"]
word = random.choice(words)
guessed_word = ["_"] * len(word)
attempts = 6

guessed_letters = []

print("===== HANGMAN GAME =====")
print("Guess the word one letter at a time!")
print("You have 6 incorrect attempts.")

while attempts > 0 and "_" in guessed_word:

    print("\nWord:", " ".join(guessed_word))
    print("Incorrect attempts left:", attempts)

    guess = input("Enter a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a alphabet!")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)
    if guess in word:
        print("Correct guess!")

        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess

    else:
        print("Wrong guess!")
        attempts -= 1

if "_" not in guessed_word:
    print("\nCongratulations! You won!")
    print("The word is:", word)

else:
    print("\nGame Over!")
    print("The correct word was:", word)
