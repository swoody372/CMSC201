
def test_x_even():
    x = int(input('tell me x: '))
    if x % 2 == 0:
        print(x, ' is even')
    else:
        print(x, 'is odd')


for i in range(1):
    print('about to call my_function')
    test_x_even()
    print('my_function has returned')


s = input('tell me a story')
print(s.lower())
print(s.upper())


def square_me(x):
    print(x ** 2)


square_me(5)
square_me(17)
square_me(21)


# int float string   ,  python actually doesn't know what types we expect, could use type hints  :int :float :string
def my_function(x, f, s):
    print(x + 3, 'is an int')
    print(f + 0.21, 'is a float')
    print(s + 'hello', 'is a string')


my_function(3, 6.3, 'whatever')

MAGIC_STR = 'magic'


def magic_function(the_string):
    if MAGIC_STR in the_string:
        print('Magic is in the string!')
    if '2' in the_string or 'two' in the_string:
        print('there is no such thing as two')


magic_function('Do you believe in magic?')


def happy_function(the_string):
    print('i am pretty happy')
    the_string += ' :) \u263a '
    return the_string


new_string = happy_function('am i happy? ')
print(new_string)


def change_me(x):
    # temporary x called local variable, only exists when the function exists, is being run
    # this x is not the global x, it's a local copy with the same name
    # can return to keep it
    x += 1
    print('in the function x = ', x)
    return x


# global variables live as long as the program lives
x = 5
x = change_me(x)
print('outside the function', x)

"""
    mutability
    int, str, bool, float are all immutable in python
"""


def new_function(x, y):
    if abs(x - y) > 50:
        return 'x and y are far apart'
    else:
        return 'x and y are close together'


result = new_function(50, 1000)
print(result)


def change_me_string(the_string):
    the_string += ' and this too'
    return the_string


my_string = 'something something something turtles'
the_new_string = change_me_string(my_string)
print(the_new_string)


# BIG EXCEPTION: lists, dictionaries, classes
def change_me_list(a_list):
    a_list.append(3)
    print(a_list)
    return a_list


my_list = [1, 2, 3, 4, 5]
# didn't get assigned back to my list how tf
change_me_list(my_list)
# mutable things (lists, dictionaries, classes) pass by reference
# immutables (int,bool,str) pass by value (copy of original)
print(my_list)
# if this makes a copy, what happens
# if it uses the original list somehow it should be
