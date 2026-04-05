"""
    Filename: mad_py_lib.py
    Author: Spencer Woodbury
    Date:
    Section: 22
    E-mail: spencew2@umbc.edu
    Description: the program makes a mad-lib with the user's input words
"""
name = input('What is your name ')
subject_or_noun = input('Name a subject/noun ')
adjective = input('Name an adjective ')
verb = input('Name a verb ')
different_noun = input('Name a different noun ')

print(f'Hello {name}, we are going to have an amazing semester'
      f' learning {subject_or_noun}, it\'s going to be {adjective} so don\'t '
      f'worry if you need to {verb} from a {different_noun}')


