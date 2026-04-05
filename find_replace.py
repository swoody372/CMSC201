"""
File: find_replace
Author: Spencer Woodbury
Date: 4/5/2024
Section: 20
E-mail: spencew2@umbc.edu
Description: This program takes three arguments and replaces them?
"""


# function finds what its replacing, calls without it, adds replacement
def find_replace(big_string, find_string, replace):

    if not big_string:
        return ''

    if big_string[:len(find_string)] == find_string:
        return replace + find_replace(big_string[len(find_string):], find_string, replace)
    else:
        return big_string[0] + find_replace(big_string[1:], find_string, replace)


# main function calls with the sentence of what is replacing what and prints the replacement string
if __name__ == '__main__':
    print(find_replace('abab', 'ab', 'cd'))
    print(find_replace('check for chickens churlish church', 'ch', 'p'))
    print(find_replace('once upon a time there were three mice', 'mice', 'little pigs'))

