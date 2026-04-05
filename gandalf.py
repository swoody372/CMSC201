"""
File: gandalf.py
Author: Spencer Woodbury
Date: 2/15/2024
E-mail: spencew2@umbc.edu
Description: This program guesses which Lord of the Rings character you are
"""

race = input('Which race are you? (human/dwarf/elf/maiar/hobbit) ')

# humans section
if race.lower() == 'human':
    king = input('Are you the King of Gondor? ')
    if king.lower() == 'yes' or king.lower() == 'y':
        print('You are Aragorn son of Arathorn')
    else:
        ring_from_frodo = input('Did you try to take the ring from Frodo? ')
        if ring_from_frodo.lower() == 'yes' or ring_from_frodo.lower() == 'y':
            print('You are Boromir.')
        else:
            print('You are Theoden, probably.')

# elves section
elif race.lower() == 'elf':
    matrix = input('Were you in the matrix? ')
    if matrix.lower() == 'yes' or matrix.lower() == 'y':
        print('You are Elrond.')
    else:
        print('You are Legolas.')

# maiar section
elif race.lower() == 'maiar':
    good_or_evil = input('Are you good or evil? ')
    if good_or_evil.lower() == 'good':
        print('You are Gandalf.')
    else:
        one_ring = input('Did you forge the One Ring? ')
        if one_ring.lower() == 'yes' or one_ring.lower() == 'y':
            print('You are Sauron.')
        else:
            print('You are Saruman.')

# hobbit section
elif race.lower() == 'hobbit':
    carry = input('Do you carry the One Ring? ')
    if carry.lower() == 'yes' or carry.lower() == 'y':
        print('You are Frodo Baggins.')
    else:
        gardener = input('Are you a gardener? ')
        if gardener.lower() == 'yes' or gardener.lower() == 'y':
            print('You are Samwise.')
        else:
            print('You are either Merry or Pippin.')

#dwarf section
elif race.lower() == 'dwarf':
    print('You are Gimli son of Gloin.')

# orc section
else:
    print('You are an Orc.')