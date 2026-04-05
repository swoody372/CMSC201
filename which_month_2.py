"""
File: which_month_2.py
Author: Spencer Woodbury
Date: 2/23/2024
Section: 40
E-mail: spencew2@umbc.edu
Description:

"""
if __name__ == '__main__':

    month_list = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August',
                  'September', 'October', 'November', 'December']

    current_month = int(input('What month are we starting in? (enter as an int) '))

    if 1 <= current_month <= 12:
        future = int(input('How many months into the future should we go? (enter as an int) '))

        future_month = (current_month + future) % 12
        actual_future_month = month_list[future_month - 1]
        print('The month will be', actual_future_month)
    else:
        print('That is not a month between 1 and 12.')
