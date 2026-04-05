"""
File: fast_food.py
Author: Spencer Woodbury
Date: 3/7/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: This program returns the cost of the users food fast_food_order.
"""


def fast_food_receipt(fast_food_order):
    """
    :param fast_food_order: the fast food order from the main function
    :return: the total price of the fast food order
    """
    total_price = 0
    price = [5.00, 3.00, 2.50, 8.50, 4.00]
    burger = False
    drinks = False

    for i in range(len(order_list)):
        if 'burger' in fast_food_order[i] or 'sandwich' in fast_food_order[i]:
            total_price += price[0]
            burger = True
        elif fast_food_order[i] == 'fries':
            total_price += price[1]
        elif 'coke' in fast_food_order[i] or 'sprite' in fast_food_order[i] or 'mountain dew' in fast_food_order[i]:
            total_price += price[2]
            drinks = True
        else:
            total_price += price[4]

    # Only does 1 combo!!!!!
    if burger and drinks and 'fries' in fast_food_order:
        total_price = total_price - 5.00 - 3.00 - 2.50 + price[3]  # I think this needs to be redone

    return total_price


if __name__ == '__main__':

    type_of_item = ['burger', 'fries', 'drinks', 'combo', 'anything else']

    order_list = []
    ordering = True
    while ordering:
        order = input('What would you like to order? ')
        if order.lower() == 'place order':
            ordering = False
        else:
            order_list.append(order)

    receipt = fast_food_receipt(order_list)
    print('The total bill is', receipt)
