"""
File: grocery_list.py
Author: Spencer Woodbury
Date: 3/1/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: The user is going grocery shopping with a shopping list. The program tracks what they forgot to
purchase on the list and what items they bought.
"""

if __name__ == '__main__':

    grocery_list = ["eggs", "bread", "butter", "milk"]
    receipt_list = []

    shopping = True
    while shopping:
        add_to_list = input('What do you want to pick up at the store? (quit to exit) ')
        if add_to_list.lower() == 'quit':
            shopping = False
        else:
            receipt_list.append(add_to_list)
            x = 0
            while x < len(grocery_list):
                if add_to_list == grocery_list[x]:
                    grocery_list.remove(grocery_list[x])
                else:
                    x += 1

    unpurchased = ", ".join(grocery_list)
    if not unpurchased:
        print('You have everything you need.')
    else:
        print('You still need', unpurchased)

    receipt = ", ".join(receipt_list)
    if not receipt:
        print('Did you even go to the store?')
    else:
        print('You have bought', receipt)
