import random
secret = random.randint(1, 50)
for i in range(1, 8):
    guess = int(input("Enter your guess: "))
    if guess > secret:
        print("Too high")
    elif guess < secret:
        print("Too low")
    else:
        print("Correct!")
        print("Guesses used:", i)
        break
else:
    print("You lost!")
    print("Secret number was:", secret)