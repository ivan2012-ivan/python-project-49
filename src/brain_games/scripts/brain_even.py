from random import random
import prompt
from brain_games.cli import welcome_user 

def even_numbered():
    i = 0
    name = welcome_user()
    while i < 3:
        num = round(random()*100)
        print (num)
        user = prompt.string()
        i += 1

        if num % 2 == 0:
            answer = 'yes'
        else:
            answer = 'no'

        if answer != user:
            print (f"'{user}' is the wrong answer ;(. The correct answer was '{answer}'.\nLet's try again, {name}")
            return
        else:
            print ('Correct!')

    print (f'Congratulations, {name}!')


if __name__ == '__main__':
    even_numbered()