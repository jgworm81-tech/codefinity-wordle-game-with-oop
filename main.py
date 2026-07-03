import random

GREEN = "\033[92m"
GRAY = "\033[90m"
YELLOW = "\033[93m"
RESET = "\033[0m"


class WordProvider:
    def __init__(self):
        self.words = [
            "apple", "grape", "mango", "peach", "berry",
            "lemon", "melon", "chili", "olive", "cocoa"
        ]

    def get_word(self):
        return random.choice(self.words).lower()


class GuessValidator:
    def is_valid(self, guess, secret):
        guess = guess.strip()

        if len(guess) != len(secret):
            print(f"Invalid guess length, expected {len(secret)} letters.")
            return False

        if not guess.isalpha():
            print("Guess must contain only letters.")
            return False

        return True

    def validate(self, guess, secret):
        guess = guess.lower()
        secret = secret.lower()

        feedback = [f"{GRAY}{letter}{RESET}" for letter in guess]
        remaining_letters = list(secret)

        self._check_correct_positions(guess, remaining_letters, feedback)
        self._check_wrong_positions(guess, remaining_letters, feedback)

        return feedback

    def _check_correct_positions(self, guess, remaining_letters, feedback):
        for i in range(len(guess)):
            if guess[i] == remaining_letters[i]:
                feedback[i] = f"{GREEN}{guess[i]}{RESET}"
                remaining_letters[i] = None

    def _check_wrong_positions(self, guess, remaining_letters, feedback):
        for i in range(len(guess)):
            if feedback[i].startswith(GREEN):
                continue

            if guess[i] in remaining_letters:
                feedback[i] = f"{YELLOW}{guess[i]}{RESET}"
                remaining_letters[remaining_letters.index(guess[i])] = None


class WordleGame:
    MAX_ATTEMPTS = 6

    def __init__(self):
        self.provider = WordProvider()
        self.validator = GuessValidator()
        self.secret = None

    def play_round(self):
        self.secret = self.provider.get_word()
        attempts = 0

        while attempts < self.MAX_ATTEMPTS:
            try:
                guess = input("Enter your guess: ").lower()
            except EOFError:
                break

            if not self.validator.is_valid(guess, self.secret):
                continue

            attempts += 1

            feedback = self.validator.validate(guess, self.secret)
            print("".join(feedback))

            if guess.strip().lower() == self.secret:
                print("You guessed the word!")
                return

            print("Attempts remaining:", self.MAX_ATTEMPTS - attempts)

        print("Out of attempts.")
        print("The word was:", self.secret)


if __name__ == "__main__":
    game = WordleGame()
    game.play_round()