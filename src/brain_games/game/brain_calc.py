import prompt

from brain_games.cli import welcome_user
from brain_games.random import number, ran_oper


def calculator(name=None):
    print("Welcome to the Brain Games!")
    if name is None:
        name = welcome_user()
    print("What is the result of the expression?")
    i = 0
    while i < 3:
        num_1 = number()
        num_2 = number()
        operator = ran_oper()
        print(f"Question: {num_1} {operator} {num_2}")
        user = prompt.string("Your answer: ")
        i += 1

        if operator == "+":
            answer = str(num_1 + num_2)
        elif operator == "-":
            answer = str(num_1 - num_2)
        else:
            answer = str(num_1 * num_2)

        if answer != user:
            print(
                f"'{user}' is the wrong answer ;(. The correct answer was '{answer}'.\nLet's try again, {name}!"
            )
            return
        else:
            print("Correct!")
    print(f"Congratulations, {name}!")


if __name__ == "__main__":
    calculator()
