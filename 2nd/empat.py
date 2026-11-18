import random

secret_number = random.randint(1, 100)
guess = int(input("Guess: "))

print("Secret number: ", secret_number)
print("Guess: ", guess)

if guess > secret_number:
    print("Too High!")
elif guess < secret_number:
    print("Too Low!")
else:
    print("Correct!")