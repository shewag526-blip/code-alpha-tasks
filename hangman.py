import random

words =[ "python","robotics","hangman","internship","programing"]
word_to_guess = random.choice(words)
guessed_letters=[]
attempts = 6
display_word=["_"]*len(word_to_guess)

while attempts > 0 and "_" in display_word:
    print("\nWord:", " ".join(display_word))
    print("Attempts left:", attempts)
    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word_to_guess:
        print("Good guess!")
        for i in range(len(word_to_guess)):
            if word_to_guess[i] == guess:
                display_word[i] = guess
    else:
        print("Wrong guess!")
        attempts -= 1

    
    print("Word:", " ".join(display_word))


if "_" not in display_word:
    print("\n congrojulations ! you guessed the word:", word_to_guess)
else:
    print("\n Game over! The word was:", word_to_guess)
