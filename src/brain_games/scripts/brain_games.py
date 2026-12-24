from brain_games.cli import welcome_user
from brain_games.module import greet
from brain_games.game.brain_calc import calculator
from brain_games.game.brain_even import even_numbered
from brain_games.game.brain_gcd import nod
from brain_games.game.brain_progression import progression
from brain_games.game.brain_prime import prime



def main():
    greet()
    name = welcome_user()
    even_numbered(name)
    calculator(name)
    nod(name)
    progression(name)
    prime(name)

if __name__ == '__main__':
    main()