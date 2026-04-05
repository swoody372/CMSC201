"""
File: draw_a_square.py
Author: Spencer Woodbury
Date: 2/22/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: The program will draw a square with the height and length specified by the user
"""
if __name__ == '__main__':

    vertical = int(input('How many rows (vertical) do you want? '))
    horizontal = int(input('How many rows (horizontal) do you want? '))

    # that top row
    for i in range(horizontal):
        print('*', end='')
    print('\n', end='')

    for i in range(vertical-2):
        print('*', end='')
        for f in range(horizontal - 2):
            print(' ', end='')
        print('*', end='')
        print('\n', end='')

    # that bottom row
    for i in range(horizontal):
        print('*', end='')
    print('\n', end='')




