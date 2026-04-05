"""
File: orbital_station.py
Author: Spencer Woodbury
Date: 2/16/2024
E-mail: spencew2@umbc.edu
Description: This program calculates the RPM required or the radius an
orbital station given the other parameter.
"""

control = input('Do you want to control the rotation speed, or the station radius? ')
if control.lower() == 'rotation speed':
    given_radius = float(input('what is the radius of the station? (in m) '))
    rotation_speed = (60 / (2 * 3.14) * (9.8 / given_radius) ** (1 / 2))
    print(f'The rotation speed is {rotation_speed} rpm')

elif control.lower() == 'station radius':
    given_rpm = float(input('What speed in rpm do you want the station to rotate? '))
    r_station = (9.8 / (((2 * 3.14 * given_rpm) / 60) ** 2))
    print(f'The station radius is {r_station} meters')








