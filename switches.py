"""
File: switches.py
Author: Spencer Woodbury
Date: 2/15/2024
E-mail: spencew2@umbc.edu
Description: This program is a mini rpg game where you need to solve a puzzle.
There is a door with two knobs and a switch.
"""

# dealing with knob1
knob1 = int(input('What is the position of the first knob? (Enter 1-12) '))

if knob1 < 1 or knob1 > 12:
    print('The knob needs to be set to 1-12')
    knob1 = False
else:
    if knob1 % 2 == 0:
        knob1 = True
    else:
        knob1 = False
        print('hint hint this knob should be even')

# dealing with knob2
knob2 = int(input('What is the position of the second knob? (Enter 1-12) '))

if knob2 < 1 or knob2 > 12:
    knob2 = False
    print('The knob needs to be set to 1-12')
else:
    if knob2 % 2 != 0:
        knob2 = True
    else:
        knob2 = False
        print('hint hint this knob should be odd')

# dealing with the switch
switch = input('What is the position of the switch? (Enter up or down) ')
if switch.lower() == 'up':
    switch = True
elif switch.lower() == 'down':
    switch = False
else:
    print('The switch is either up or down.')

# ending outcomes
if knob1 and knob2 and switch:
    print('The door opens, you get all the loot.')
elif not knob1 and not knob2 and not switch:
    print('The handle doesn\'t budge.')
elif not knob1 or not knob2 or not switch:
    print('The door clanks, but does not open, try again.')




