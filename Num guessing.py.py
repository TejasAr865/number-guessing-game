import random

secret =random.randint(1,100)
guess = 0
attempts = 0
while guess != secret and attempts < 7:
    guess = int(input("Guess the num from 1 to 100 : "))
    attempts += 1
    print("You guessed ", guess)
    if guess== secret:
        print("Right guess",attempts,"tries")
    elif guess < secret:
        print("Too Low")
    else :
        print("Too High")
if guess!= secret:
    print("Game Over", "the number was ",secret)