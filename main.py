import random

words = ["python", "game", "code", "simple", "guess"]
word = random.choice(words)
scrambled = "".join(random.sample(word, len(word)))

print("Unscramble this word:", scrambled)
guess = input("Your guess: ")

if guess == word:
    print("✅ Correct!")
else:
    print("❌ Wrong, it was:", word)
