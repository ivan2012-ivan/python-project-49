from random import random, choice
import prompt
from brain_games.cli import welcome_user 
from brain_games.random import number, ran_oper

def nod(name=None):
    if name is None:
        name = welcome_user()
    print('Find the greatest common divisor of given numbers.')
    i = 0
    while i < 3:
        num_1 = number()
        num_2 = number()
        print (f'Question: {num_1} {num_2}')
        user = prompt.string()
        print (f'Your answer: {user}')
        i += 1

        if num_1 == 0 or num_2 == 0:
            answer = 0
        elif num_1 < num_2:
            while num_1 != 0:
                num_3 = num_2 % num_1
                num_2 = num_1
                num_1 = num_3
            answer = str(num_2)
        elif num_2 < num_1:
            while num_2 != 0:
                num_3 = num_1 % num_2
                num_1 = num_2
                num_2 = num_3
            answer = str(num_1)
        else: 
            answer = num_1

        if answer != user:
            print (f"'{user}' is the wrong answer ;(. The correct answer was '{answer}'.\nLet's try again, {name}!")
            return
        else:
            print ('Correct!')
    print (f'Congratulations, {name}!')
    


if __name__ == '__main__':
    nod()
