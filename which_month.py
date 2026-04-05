"""
File: which_month.py
Author: Spencer Woodbury
Date: 2/16/2024
E-mail: spencew2@umbc.edu
Description: This program determines the month depending
on the month depending on the user's input
"""

current_month = int(input('What month is it now? (as int) '))

if 1 <= current_month <= 12:
    future = int(input('How many months into the future should we go? (as int) '))
    future_month = (current_month + future) % 12
    if future_month == 1:
        print('The month will be January')
    elif future_month == 2:
        print('The month will be February')
    elif future_month == 3:
        print('The month will be March')
    elif future_month == 4:
        print('The month will be April')
    elif future_month == 5:
        print('The month will be May')
    elif future_month == 6:
        print('The month will be June')
    elif future_month == 7:
        print('The month will be July')
    elif future_month == 8:
        print('The month will be August')
    elif future_month == 9:
        print('The month will be September')
    elif future_month == 10:
        print('The month will be October')
    elif future_month == 11:
        print('The month will be November')
    elif future_month == 12:
        print('The month will be December')
else:
    print('That is not a month between 1 and 12.')
