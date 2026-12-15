from random import random, choice
import prompt
from brain_games.cli import welcome_user 

def calculator():
    i = 0
    name = welcome_user()
    while i < 3:
        num_1 = round(random()*100)
        num_2 = round(random()*100)
        operators = ['+', '-', '*']
        operator = choice(operators)
        print (f'{num_1} {operator} {num_2}')
        user = prompt.string()
        i += 1

        if operator == '+':
            sum = str(num_1 + num_2)
        elif operator == '-':
            sum = str(num_1 - num_2)
        else: 
            sum = str(num_1 * num_2)

        if sum != user:
            print (f"'{user}' is the wrong answer ;(. The correct answer was '{sum}'.\nLet's try again, {name}")
            return
        else:
            print ('Correct!')
    
    print (f'Congratulations, {name}!')

if __name__ == '__main__':
    calculator()
