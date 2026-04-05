"""
File: basel.py
Author: Spencer Woodbury
Date: 2/21/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: This program runs the sum of the Euler's equation
to a number of terms.
"""
if __name__ == '__main__':
    terms = int(input('What is the number of terms you want to sum? '))
    the_sum = 0
    for n in range(terms):
        n += 1
        eulers = 1 / n ** 2
        the_sum += eulers
    print(f'The approximation for {terms} is {the_sum}')


