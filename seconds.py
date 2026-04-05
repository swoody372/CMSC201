"""
    Filename: seconds.py
    Author: Spencer Woodbury
    Date:
    Section: 22
    E-mail: spencew2@umbc.edu
    Description: the program converts time elapsed into the unit of seconds 
"""

days = int(input('How many days have elapsed? '))
hours = int(input('How many hours have elapsed? '))
minutes = int(input('How many additional minutes have elapsed? '))
seconds = int(input('How many additional seconds have elapsed? '))

total = 86400 * days + 3600 * hours + 60 * minutes + seconds

print(f'The total amount of time elapsed is {total} seconds')