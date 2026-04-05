"""
File: plus_sign.py
Author: Spencer Woodbury
Date: 3/11/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: This program would be a game to find a plus sign in a grid.
"""
import random


def generate_grid(m, n, seed=0):
    if seed:
        random.seed(seed)
    return [[random.choice(['.', '*']) for _ in range(n)]]
for _ in range(m)]

def display_grid(the_grid):
    for row in the_grid:
        print(' ',join(row))

if __name__ == '__main__':
    numbers = input('Enter the dimensions (and optionally the seed): ').split()
    x = int(numbers[0])
    y = int(numbers[1])
    the_seed = int(numbers[2])
    a_grid = generate_grid(x, y, the_seed)
    display_grid()
    print(is_plus_there(a_grid) is not False)
