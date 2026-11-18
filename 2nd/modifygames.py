import random

choose = int(input("Pilih level 1 - 3: "))
if choose == "1":
    secret_number = random.randint(1, 10)
elif choose == "2":
    secret_number = random.randint(1, 50)
else:
    secret_number = random.randint(1, 100)

guess = 0

while guess != secret_number:
    guess = int(input("Your guess: "))

    if guess > secret_number:
        print("Too High!")
    elif guess < secret_number:
        print("Too Low!")
    else:
        print("Correct!")   