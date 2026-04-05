"""
File:         FILENAME.py
Author:       Spencer Woodbury
Date:         3/14/2024
Section:      YOUR SECTION NUMBER
E-mail:       USERNAME@umbc.edu
Description:  YOUR DESCRIPTION GOES HERE AND HERE
              YOUR DESCRIPTION CONTINUED SOME MORE
"""


def sum_list(numbers):
    """
    Sums a list of integers
    :param numbers: a list of integers
    :return: the sum of the integers in numbers
    """
    total = 0
    for i in range(len(numbers)):
        total += int(numbers[i])
    return total


def get_string_lengths(the_list):
    """
    Given a list of strings, return a list of integers representing
    the lengths of the input strings
    :param the_list: a list of the length of the strings
    :return: a list of integers representing the lengths of the input strings
    """
    list_count = []
    for i in range(len(the_list)):
        count = 0
        for n in range(len(the_list[i])):
            count += 1
        list_count.append(count)
    return list_count


def get_names():
    """
    Asks the user for a list of names
    :return: a list of strings for the names the user entered
    """
    name_list = []
    n = False
    while not n:
        user = input('Enter a name, STOP to stop: ')
        if user == 'STOP':
            n = True
        else:
            name_list.append(user)
    return name_list


if __name__ == '__main__':
    kitties = [
        "Jules",
        "Stubby",
        "Tybalt",
        "Scooter",
        "KC",
        "Garfield",
        "Bucky"
    ]

    # print the sum of the lengths of the strings in kitties
    string_length_kitties = get_string_lengths(kitties)
    sum_of_kitties = sum_list(string_length_kitties)
    print(f'There are {sum_of_kitties} letters in kitties.')

    puppers = [
        "Charlie",
        "Chuck",
        "Chuckadero",
        "Char",
        "Charmander",
        "Charles, Lord of Hearts, King of Snuggles"
    ]

    # prints the sum of the lengths of the strings in puppers
    string_length_puppers = get_string_lengths(puppers)
    sum_of_puppers = sum_list(string_length_puppers)
    print(f'There are {sum_of_puppers} letters in puppers.')

    # gets names from the user and reports how many letters are in all the names
    users_names = get_names()
    string_length_users = get_string_lengths(users_names)
    sum_user_names = sum_list(string_length_users)
    print(f'There are {sum_user_names} letters in the names you entered.')





