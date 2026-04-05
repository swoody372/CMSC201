"""
File: number_guesser.py
Author: Spencer Woodbury
Date: 2/29/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: This program is a number guesser that tries to guess the user's number
by asking it questions.
"""

import sys
from random import randint, seed

if len(sys.argv) >= 2:
    seed(sys.argv[1])

if __name__ == '__main__':

    number = randint(1, 100)

    count = 0
    correct = False

    while not correct:
        guess = int(input('Guess a number between 1 and 100: '))
        count += 1

        if guess == number:
            correct = True
            print(f'You guessed the value! It took you {count} steps')
        elif guess < number:
            print('Your guess is too low')
        elif guess > number:
            print('Your guess is too high.')
