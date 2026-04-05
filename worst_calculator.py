"""
    Lab 1
    worst_calculator

"""

integer1 = int(input('Enter integer 1: '))
integer2 = int(input('Enter integer 2: '))

float1 = float(input('Enter float 1: '))
float2 = float(input('Enter float 2: '))
float3 = float(input('Enter float 3: '))


sum_integers = integer1 + integer2
product_floats = float1 * float2 * float3

print(f'The sum of the integers {integer1} and {integer2} is {sum_integers} \n'
      f'The product of the floats {float1},{float2},and {float3} is {product_floats}')
