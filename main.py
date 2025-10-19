import random


def get_scrambled_word(word):
    word_list = list(word)
    random.shuffle(word_list)
    return ''.join(word_list)


def word_scramble():
    words = ["python", "computer", "pizza", "banana", "keyboard",
             "guitar", "programming", "school", "dragon", "flower"]
    word = random.choice(words)
    scrambled = get_scrambled_word(word)

    print("🔀 Welcome to the Word Scramble Game!")
    print(f"Unscramble this word: {scrambled}")

    attempts = 3

    while attempts > 0:
        guess = input("Your guess: ").lower()

        if guess == word:
            print("🎉 Correct! You guessed it right!")
            break
        else:
            attempts -= 1
            if attempts > 0:
                print(f"❌ Wrong! Try again. ({attempts} attempts left)")
            else:
                print(f"😞 Out of attempts! The correct word was '{word}'.")


if __name__ == "__main__":
    word_scramble()
