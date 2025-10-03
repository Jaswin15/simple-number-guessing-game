import random
def main():
    print("Welcome to number guessing game")
    print("Enter number between 1 and 100")
    number = random.randint(1,100)
    attempts = 0
    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            if guess < number:
                print("Your guess is to low")
            elif guess > number:
                print("Your guess is to high")
            else:
                print(f"guessed in {attempts} attempts")
                break
        except ValueError:
            print("Invalid input please enter a valid number")
if __name__ == "__main__":
    main()