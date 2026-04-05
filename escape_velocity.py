"""
    Filename: escape_velocity.py
    Author: Spencer Woodbury
    Date:
    Section: 22
    E-mail: spencew2@umbc.edu
    Description: the program calculates the velocity required to escape
    the gravitational pull of an object starting from a specific radius
"""
g = 6.67 * 10 ** -11

planet = input('What body are you launching from? ')
m = float(input('Enter the mass of the planet in scientific notation with the floating number first: '))
m_power = int(input('What power of 10 is this? '))
r = float(input(f'Enter the radius from the center of {planet} in scientific notation with the floating number first:  '))
r_power = int(input('What is the radius/distance exponent? '))

mass = m * 10 ** m_power
radius = r * 10 ** r_power

v_esc = ((2 * g * mass) / radius) ** (1/2)

print(f'The escape velocity required for {planet} is {v_esc}')
