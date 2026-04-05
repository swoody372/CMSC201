"""
File: int_log.py
Author: Spencer Woodbury
Date: 4/4/2024
Section: 20
E-mail: spencew2@umbc.edu
Description: This program determines the power of a logarithm given the base and the number.
"""


# recursive function runs until the number is less than the base
def int_log(base, number):
    if number < base:
        return 0
    else:
        new_number = number // base
        print('new number is', new_number)
        count = 1 + int_log(base, new_number)
        print(count)
        return count


# main takes the user input and runs the recursive function
if __name__ == '__main__':
    base = int(input('What is the base of the logarithm? '))
    number = int(input('What number are we taking the log of? '))

    print(int_log(base, number))
