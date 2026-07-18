import random

# --- ASCII Art Hangman Stages ---
hangman_stages = [
    """
     -----
     |   |
     O   |
    /|\  |
    / \  |
         |
    ========""",
    """
     -----
     |   |
     O   |
    /|\  |
    /    |
         |
    ========""",
    """
     -----
     |   |
     O   |
    /|\  |
         |
         |
    ========""",
    """
     -----
     |   |
     O   |
    /|   |
         |
         |
    ========""",
    """
     -----
     |   |
     O   |
     |   |
         |
         |
    ========""",
    """
     -----
     |   |
     O   |
         |
         |
         |
    ========""",
    """
     -----
     |   |
         |
         |
         |
         |
    ========"""
]

# --- Word List ---
word_list = ["laugh","aeroplane","jungle","mirror","friend"]
secret_word = random.choice(word_list)

#----Game setup-----
guessed_letters = []
attempts_left = 6
word_display = ["_"]*len(secret_word)
print("Welcome to Hangman!")
print("Word: "," ".join(word_display))
print("Attempts left: ",attempts_left)

#----Game Loop----
while attempts_left>0 and "_" in word_display:
    guess = input("Guess a letter:").lower()
    if guess in guessed_letters:
        print("You already guessed that letter! Try again.")
    elif guess in secret_word:
        print(f"Good guess!'{guess}'is in the word!")
        guessed_letters.append(guess)
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                word_display[i] = guess
    else:
        print(f"Wrong! '{guess}' is not in the word.")
        guessed_letters.append(guess)
        attempts_left-=1
    print(hangman_stages[attempts_left])
    print("Word: ", " ".join(word_display))
    print("Attempts left:",  attempts_left)
    print("Guessed letters: ", guessed_letters)
    print() 
if "_" not in word_display:
    print(hangman_stages[attempts_left])
    print(f"\n🎉 YOU WIN! The word was '{secret_word}'!")
    print(f"You guessed it with {attempts_left} attempts remaining!")
else:
    print(hangman_stages[0])
    print(f"\n💀 GAME OVER! The word was '{secret_word}'.")
    print("Better luck next time!")