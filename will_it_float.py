"""
File: will_it_float.py
Author: Spencer Woodbury
Date: 2/14/2024
E-mail: spencew2@umbc.edu
Description: This program determines if an object will float, sink, or have neutral buoyancy
"""

name = input('What is the name of the object? ')
mass = float(input('What is the weight of the object? '))
volume = float(input('What is the volume of the object? '))

density = mass / volume

if density > 1000:
    print(f'{name} will sink')

if density == 1000:
    print(f'{name} has neutral buoyancy')

if density < 1000:
    print(f' density is {density} \n {name} will float')

