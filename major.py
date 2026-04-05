"""
File: major.py
Author: Spencer Woodbury
Date: 2/15/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: The program asks user about their major and
determines the grade they need
"""

major = input('Please enter your major: ')
if major.lower() == 'cmsc' or major.lower() == 'cmpe':
    print('You need to earn at least a B for CMSC 201 to count.')
else:
    print('You need at least a C for CMSC 201 to count.')

