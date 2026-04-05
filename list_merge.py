"""
File: list_merge.py
Author: Spencer Woodbury
Date: 2/23/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: This program merges 2 lists together as a single list
"""
if __name__ == '__main__':
    number_elements = int(input('How many elements do you want in each list? '))

    first_list = []
    second_list = []

    # for i in range(number_elements):    maybe the way to go

    # define the elements for the first list
    for i in range(number_elements):
        elements_first = input('What do you want to put in the first list? ')
        first_list.append(elements_first)

    # define the elements for the second list
    for i in range(number_elements):
        elements_second = input('What do you want to put in the second list? ')
        second_list.append(elements_second)

    merged_list = []

    for n in range(number_elements):
        adding = first_list[n]
        more_adding = second_list[n]
        merged_list.append(adding)
        merged_list.append(more_adding)

    print('The first list is ', first_list, '\nThe second list is ', second_list)
    print('The merged list is', merged_list)


