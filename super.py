"""
File: super.py
Author: Spencer Woodbury
Date: 2/15/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: The program asks user if ther're a hero or villain
"""

hero_or_villain = input('Are you a hero or a villain? ')
if hero_or_villain.lower() == 'villain':
    name = input('What is your name? ')
    print(f'{name} sounds pretty evil')

elif hero_or_villain.lower() == 'hero':
    saved = int(input('How many people have you saved? '))
    if saved <= 10:
        print('Go on more patrols!')
    elif 10 < saved < 100:
        print('Sounds like you\'re making a difference! ')
    elif saved >= 100:
        print('Wow, great job saving the city!')