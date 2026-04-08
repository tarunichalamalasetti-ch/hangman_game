import random
words = ["apple", "tiger", "chair", "plant", "house"]
word = random.choice(words)
guessed_word = ["_"] * len(word)
attempts = 6
print("🎮 Welcome to Hangman Game!")
while attempts > 0 and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    print("Attempts left:", attempts)
    guess = input("Enter a letter: ").lower()
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
        print("✅ Correct!")
    else:
        attempts -= 1
        print("❌ Wrong!")
if "_" not in guessed_word:
    print("\n🎉 You Win! Word was:", word)
else:
    print("\n💀 You Lost! Word was:", word)