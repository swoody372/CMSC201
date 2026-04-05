"""
File: how_deep
Author: Spencer Woodbury
Date: 4/5/2024
Section: 20
E-mail: spencew2@umbc.edu
Description: This program calculates the depth of lists the user is passed.
"""
import random


# recursive function to determine the depth of the list
def how_deep(list_struct):
    pass


# test driver code that produces samples to test out with
def make_list_structure(max_depth, p=.8):
    if max_depth and random.random() < p:
        new_list = []
        for i in range(5):
            sub_list = make_list_structure(max_depth - 1, p * .9)
            if sub_list is not None:
                new_list.append(sub_list)
        return new_list


# main calls and tests different lists
if __name__ == '__main__':
    print(how_deep([[[], [], [], [[[]]]], []]))
    print(how_deep([]))
    print(how_deep([[], []]))
    print(how_deep([[[]], [], [[]], [[[]]]]))
    print(how_deep([[[[], [[]], [[[]]], [[[[]]]]]]]))
    print(how_deep([[[], []], [], [[], []]]))
