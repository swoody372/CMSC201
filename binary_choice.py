"""
File: binary_choice.py
Author: Spencer Woodbury
Date: 4/5/2024
Section: 20
E-mail: spencew2@umbc.edu
Description: This program determines the possible binary sequence for the number of characters
and number of 1s.
"""


# recursive function that determines possible binary sequences
def a_binary_choice(n, k, current=''):
    """
    :param n: sequence length
    :param k: number of 1s
    :param current: default argument
    """
    if n == 0:
        if k == 0:
            print(current)
        return
    if k > 0:
        a_binary_choice(n - 1, k - 1, current + '1')

    if n - k > 0:
        a_binary_choice(n - 1, k, current + '0')


# running the main tests the recursive function
if __name__ == '__main__':
    # cry
    a_binary_choice(3,1)






