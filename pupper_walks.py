"""
    Filename: pupper_walks.py
    Author: Spencer Woodbury
    Date:
    Section: 22
    E-mail: spencew2@umbc.edu
    Description: This program calculates how long you walk pupper each year
"""
name = input('What is pupper\'s real name? ')
days_per_week = int(input(f'How many times do you walk {name} per week '))
miles = int(input('How long is the walk, in miles? '))
minutes = int(input('How many minutes does it take you to walk a mile? '))

distance = miles * days_per_week * 52
hours = miles * minutes / 60 * days_per_week * 52

print(f'Your dog\'s name is {name}, and you have walked {distance} miles this year, in {hours} hours.')
