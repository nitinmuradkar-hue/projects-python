import random

n = random.randint(1, 10)
a = -1
guesses = 1

while(a != n):
    a = int(input("Guess The Number:  "))

    if(a > n):
        print("Enter The Lower Number Please...")
        guesses += 1

    elif(a < n):
        print("Enter The Greater Number Please...")
        guesses += 1

print(f"You have guessed the number {n} correctly in {guesses} attempts") 