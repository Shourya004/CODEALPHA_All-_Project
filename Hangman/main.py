import random

word_list = [
    "python", "apple", "banana", "orange", "computer",
    "keyboard", "hangman", "programming", "school"
]

chosen_word = random.choice(word_list)
word_length = len(chosen_word)

display = ["_"] * word_length
lives = 6
guessed_letters = []

print("Welcome to Hangman!")

game_over = False

while not game_over:
    print("\nWord:", " ".join(display))
    print("Lives left:", lives)

    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in chosen_word:
        for position in range(word_length):
            if chosen_word[position] == guess:
                display[position] = guess
    else:
        lives -= 1
        print(f"'{guess}' is not in the word.")

    if "_" not in display:
        game_over = True
        print("\n You Win!")
        print("Word:", chosen_word)

    if lives == 0:
        game_over = True
        print("\n You Lose!")
        print("The word was:", chosen_word)