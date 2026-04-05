"""
File: perrin.py
Author: Spencer Woodbury
Date: 4/4/2024
Section: 20
E-mail: spencew2@umbc.edu
Description:  This program uses a recursive function to find the perrin numbers
"""


# the function for finding the perrin numbers
def perrin(n):
    if n == 0:
        return 3
    elif n == 1:
        return 0
    elif n == 2:
        return 2
    else:
        perrin_number = perrin(n - 2) + perrin(n - 3)
        return perrin_number


# to print the sample output
if __name__ == '__main__':
    for i in range(20):
        print(i, '\t', perrin(i))


# good for testing individual values
def test():
    test_num = int(input('What Pn do you want to compute? '))
    while test_num != -1:
        print(test_num, perrin(test_num))
        test_num = int(input('What Pn do you want to compute? '))
