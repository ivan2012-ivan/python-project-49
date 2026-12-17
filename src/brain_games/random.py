from random import random, choice

def number():
    num = round(random()*100)
    return num

def ran_oper():
    operators = ['+', '-', '*']
    ran_oper = choice(operators)
    return ran_oper