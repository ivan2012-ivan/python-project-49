from random import random, choice, randint
import prompt
from brain_games.cli import welcome_user 
from brain_games.random import number, ran_oper, index, step

def progression(name=None):
    if name is None:
        name = welcome_user()
    print('What number is missing in the progression?')
    i = 0
    s = 1
    num_new = ''

    while i < 3:
        num = number()
        ind = index()
        random = randint(0, ind)
        st = step()

        while s <= ind:
            currentElement = num + s * st
            if s == random:
                num_new = num_new + ' ' + '...'
            else:
                num_new = num_new + ' ' + str(currentElement)
            s += 1
        
        print (f'Question:{num_new}')
        user = prompt.string()
        print (f'Your answer: {user}')

        s = 0
        num_new = ''
        currentElement = 0
        
        answer = str(num + random * st)
        i += 1

        if answer != user:
            print (f"'{user}' is the wrong answer ;(. The correct answer was '{answer}!'.\nLet's try again, {name}")
            return
        else:
            print ('Correct!')

        answer = 0 

    print (f'Congratulations, {name}!')
        

if __name__ == '__main__':
    progression()