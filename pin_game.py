import random


def evaluate_guess(secret_pin: str, guess: str) -> tuple[int, int]:
    """Return (correct_position, wrong_position)."""
    correct_position = sum(s == g for s, g in zip(secret_pin, guess))

    # Count shared digits, then remove exact matches to get misplaced matches.
    shared = sum(min(secret_pin.count(d), guess.count(d)) for d in "0123456789")
    wrong_position = shared - correct_position

    return correct_position, wrong_position


def main() -> None:
    secret_pin = f"{random.randint(0, 9999):04d}"

    for attempt in range(1, 11):
        guess = input(f"Attempt {attempt}/10 - Enter a 4-digit PIN guess: ").strip()

        while not (len(guess) == 4 and guess.isascii() and guess.isdigit()):
            guess = input("Invalid input. Enter exactly 4 digits: ").strip()

        correct_position, wrong_position = evaluate_guess(secret_pin, guess)

        print(f"Correct digit and position: {correct_position}")
        print(f"Correct digit but wrong position: {wrong_position}")

        if correct_position == 4:
            print("SYSTEM UNLOCKED")
            return

    print("SYSTEM LOCKED")


if __name__ == "__main__":
    main()
