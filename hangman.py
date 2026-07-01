import random

# Function to play the game
def play_game():

    words = ["python", "apple", "orange", "school", "banana"]

    word = random.choice(words)

    guessed_word = ["_"] * len(word)

    guessed_letters = []

    wrong_guesses = 0
    max_wrong = 6

    print("\n========== HANGMAN GAME ==========")
    print("Guess the hidden word!")
    print("You have", max_wrong, "wrong guesses.\n")

    while wrong_guesses < max_wrong and "_" in guessed_word:

        print("Word :", " ".join(guessed_word))
        print("Guessed Letters :", guessed_letters)
        print("Remaining Chances :", max_wrong - wrong_guesses)

        guess = input("\nEnter a letter: ").lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet.\n")
            continue

        # Check if already guessed
        if guess in guessed_letters:
            print("You already guessed that letter.\n")
            continue

        guessed_letters.append(guess)

        # Correct guess
        if guess in word:
            print("Correct Guess!")

            for i in range(len(word)):
                if word[i] == guess:
                    guessed_word[i] = guess
        else:
            print("Wrong Guess!")
            wrong_guesses += 1

        print("-" * 40)

    # Final result
    if "_" not in guessed_word:
        print("\n🎉 Congratulations!")
        print("You guessed the word:", word)
    else:
        print("\n❌ Game Over!")
        print("The correct word was:", word)


# Main program
while True:
    play_game()

    choice = input("\nDo you want to play again? (yes/no): ").lower()

    if choice != "yes":
        print("\nThank you for playing Hangman!")
        break