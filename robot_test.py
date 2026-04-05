"""
File: robot_test.py
Author: Spencer Woodbury
Date: 2/22/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: LAB3 CODE
"""

robot_or_human = input('Are you robot or human? ')
if robot_or_human.lower() == 'human':
    print('Humans must be destroyed!')
elif robot_or_human.lower() == 'robot':
    choose = input('Administer the test!\nwhich of the following would you prefer?'
          '\nA puppy\nA flower\nA large properly formatted data file\nChoose! ')
    if choose.lower() == 'puppy':
        print('Get the intruder! Get the humanoid!')
    elif choose.lower() == 'flower':
        print('That is acceptable, pass on mechanical friend.')
    elif choose.lower() == 'data file':
        print('Very good, you are a robot of some esteem.')