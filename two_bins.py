"""
File: two_bins.py
Author: Spencer Woodbury
Date: 3/1/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: This program keeps track of two bins.
"""
# This can't POSSIBLY be the way I was supposed to do this

if __name__ == '__main__':

    bin_a = []
    bin_b = []
    test = ''

    working = True
    while working:

        test = ''
        user_input = input(">>> ")
        test = test.join(user_input)
        test = test.split(' ')

        if test[0] == 'quit':
            working = False
        else:
            # adding [A or B] item
            if test[0].lower() == 'add' and test[1].lower() == 'a':
                bin_a.append(test[2])
            elif test[0] == 'add' and test[1] == 'b':
                bin_b.append(test[2])

            # display [A or B]
            if test[0].lower() == 'display' and test[1].lower() == 'a':
                display_bin_a = ', '.join(bin_a)
                print(f'Bin A Contents: {display_bin_a} ')
            elif test[0] == 'display' and test[1] == 'b':
                display_bin_b = ', '.join(bin_b)
                print(f'Bin B Contents: {display_bin_b} ')

            # removing [A or B] item that is listed
            if test[0].lower() == 'remove' and test[1].lower() == 'a':
                length_list = len(bin_a)
                x = 0
                while x < len(bin_a):
                    if bin_a[x] == test[2]:
                        bin_a.remove(test[2])  # for now removing first term
                    x += 1
                if length_list == len(bin_a):
                    print('list an item to remove please.')
            elif test[0].lower() == 'remove' and test[1].lower() == 'b':
                length_list = len(bin_b)
                x = 0
                while x < len(bin_b):
                    if bin_b[x] == test[2]:
                        bin_b.remove(test[2])  # for now removing first term
                    x += 1
                if length_list == len(bin_a):
                    print('list an item to remove please.')

            # Transfer [A or B]
            if test[0].lower() == 'transfer' and test[1].lower() == 'a':
                bin_b.append(bin_a[0])
                bin_a.remove(bin_a[0])
            elif test[0].lower() == 'transfer' and test[1].lower() == 'b':
                bin_a.append(bin_b[0])
                bin_b.remove(bin_b[0])




