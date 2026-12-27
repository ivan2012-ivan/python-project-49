from random import random
import prompt
from brain_games.cli import welcome_user
from brain_games.random import number

def even_numbered(name=None):
    if name is None:
        name = welcome_user()
    print ('Answer "yes" if the number is even, otherwise answer "no".')
    i = 0
    while i < 3:
        num = number()
        print (f'Question: {num}')
        user = prompt.string()
        print (f'Your answer: {user}')
        i += 1

        if num % 2 == 0:
            answer = 'yes'
        else:
            answer = 'no'

        if answer != user:
            print (f"'{user}' is the wrong answer ;(. The correct answer was '{answer}!'.\nLet's try again, {name}!")
            return
        else:
            print ('Correct!')
    print (f'Congratulations, {name}!')

    


if __name__ == '__main__':
    even_numbered()