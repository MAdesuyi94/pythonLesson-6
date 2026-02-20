from random import randint


def generate_random_number():
    return randint(1, 1000)


def guess_number():
    random_number = generate_random_number()
    try_count = 0
    guessed_random_number = 0
    while guessed_random_number != random_number:
        guessed_random_number = int(
            input("Guess the random number between 1 and 1000: ")
        )
        try_count += 1
        if guessed_random_number < random_number:
            print("Too low! Try again.")
            if abs(guessed_random_number - random_number) <= 10:
                print("Getting warm but still Low!")

        elif guessed_random_number > random_number:
            print("Too high! Try again.")
            if abs(guessed_random_number - random_number) <= 10:
                print("Getting warm but still High!")

    print(f"You guessed the number in {try_count} tries!!!")


def main():
    retry = True

    while retry:
        guess_number()
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again != "yes":
            retry = False
    print("Thanks for playing! Goodbye!")
