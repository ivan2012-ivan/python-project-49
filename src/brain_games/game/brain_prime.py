import prompt

from brain_games.cli import welcome_user
from brain_games.random import number


def prime(name=None):
    print("Welcome to the Brain Games!")
    if name is None:
        name = welcome_user()
    print('Answer "yes" if given number is prime. Otherwise answer "no".')
    i = 0
    while i < 3:
        num = number()
        print(f"Question: {num}")
        user = prompt.string("Your answer: ")
        if num < 2:
            answer = "no"

        if num == 2 or num == 3:
            answer = "yes"

        divider = 2
        while divider <= num / 2:
            if num % divider == 0:
                answer = "no"
                break
            divider = divider + 1

            answer = "yes"
        i += 1

        if answer != user:
            print(
                f"'{user}' is the wrong answer ;(. The correct answer was '{answer}'.\nLet's try again, {name}!"
            )
            return
        else:
            print("Correct!")
    print(f"Congratulations, {name}!")


if __name__ == "__main__":
    prime()
