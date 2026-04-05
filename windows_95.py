"""
File: windows_95.py
Author: Spencer Woodbury
Date: 2/22/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: A Windows key will be a set of 3 digits, a hyphen, and 7 more digits
"""

if __name__ == '__main__':

    key = (input('Enter the key: '))
    key = key.split("-")

    first_set = int(key[0])
    second_set = (key[1])

    the_sum = 0
    for i in range(7):
        the_sum = the_sum + int(second_set[i])
        i += 1

    if first_set % 111 == 0 or the_sum % 7 != 0:
        print('The code is not accepted.')
    else:
        print('Code Accepted!')








