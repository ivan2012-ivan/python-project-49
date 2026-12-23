from random import random, choice, randint

def number():
    num = round(random()*100)
    return num

def ran_oper():
    operators = ['+', '-', '*']
    ran_oper = choice(operators)
    return ran_oper

def index():
    i = randint(5, 10)
    return i

def step():
    s = randint(5, 10)
    return s