"""
File: list_reverse.py
Author: Spencer Woodbury
Date: 3/1/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: This program takes a string list, and reprints it in reverse fast_food_order.
"""

if __name__ == '__main__':

    # take their list
    user_list = input('Enter a list separated by commas: ')
    user_list = user_list.split(',')

    # making reverse list
    reverse_user_list = []
    for i in range(len(user_list)):
        reverse_user_list.append(user_list[len(user_list) - i - 1])

    # when reverse list made, do this to change to string list
    user_list = ','.join(reverse_user_list)
    print(user_list)
