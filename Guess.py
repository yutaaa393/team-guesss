import random
print("Welcome to the number guessing game!")

answer = random.randint(1, 100)
guess = int(input("Guess a number (1-100): "))

if guess == answer:
    print("Correct!")
elif guess > answer:
    print("太大！")
else:
    print("太小！")
