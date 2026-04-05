"""
Recursion - what is it?

    any kind of process that calls itself
    (process as in function)

    function that calls itself with a different argument
    eventually that function will sto[

    base case - there needs to be a way to stop, the base case detects this and stops the function
    from running

    think about it like a while condition, when the condition becomes false you want the loop to stop
    (there can be multiple)

    Recursive case - any case that calls the original function
    (there can be multiple)

    what if we want to calculate
    1 + 2 + 3 + 4 + 5 + ... + n (argument that we pass in to the function
"""
"""
n = int(input('what do you want to add up to? '))
total = 0
for i in range(1, n+1):
    total += i
"""


def recursive_gauss(n):
    print('entering', n)
    # base case
    if n == 0:
        print('base case')
        return 0
    # recursive case
    input('>>')
    temp = recursive_gauss(n - 1) + n
    print('leaving', n, 'the current result is ', temp)
    input('>>')
    return temp


# n = int(input('what do you want to add up to? '))
# print(recursive_gauss(n))

"""
    rg(5) = rg(4) + 5    = 10 + 5 = 15
    rg(4) = rg(3) + 4    = 6 + 4 = 10
    rg(3) = rg(2) + 3    = 3 + 3 = 6
    rg(2) = rg(1) + 2    = 1 + 2 = 3
    rg(1) = rg(0) + 1    = 0 + 1 = 1
    rg(0) = 0
"""

n = int(input('how far do you want to countdown? '))


def countdown(n):
    if n == 0:
        print('blastoff')
        return
    print(f"T = {n}")
    countdown(n - 1)


countdown(n)
"""
countdown(10) calls countdown(9)
countdown(9) calls countdown(8) ...
countdown(1) calls countdown(0)
countdown(0) says blastoff

each copy of the recursion gets its own set of local variables
"""

"""
palindromes

racecar
tacocat
gnudung
amanaplanacanalpanama
"""


def recpal(a_string):
    """
    :param a_string: a string to test if it's a palindrome
    :return: true or false, depending.
    if it is a palindrome, I know the first and last letter are the same.

    we'll test that, maybe it is
    if it's not true... return false immediately.
    """
    if len(a_string) == 0:  # or not a_string works too
        return True  # imperative this is true

    if a_string[0] != a_string[-1]:  # or a_string[len(a_string) - 1]:
        return False

    # a_string[1:-1] takes off the first letter and goes up to but doesn't include the last letter
    print(a_string[1:-1])
    return recpal(a_string[1:-1])


test_string = input('what do you want to check for palindromes ')
while test_string != 'quit':
    test_string = ''.join(test_string.split())
    print(recpal(test_string))
    test_string = input('what do you want to check for palindromes ')

"""
    factorial recursively
    
    is it true that: 
    n! = n * [(n - 1)!]
    factorial(n)
    
    n! = n * (n - 1) * (n - 2) * (n - 3) ... * 1
    0! = defined = 1
"""


def factorial(n):
    if n == 0:
        return 1
    # you have to believe that the answer to (n-1)! will come out of that
    return n * factorial(n - 1)


n = int(input('what factorial do you want? '))
while n > 0:
    print(factorial(n))
    n = int(input('what factorial do you want? '))

"""
    fibonacci numbers 
    0  1  2  3  4  5   6   7   8   9   10  11
    1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144
    add the previous two fibonacci's to get the next one
    
    f_n = f_{n-1} + f{n-2}
    fib(n) = fib(n -1) +fib(n-2)
"""


def fib(n):
    print('now calling', n)
    if n == 0 or n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)   # calling two recursions which calls a whole ass tree


n = int(input('what fib number do u want '))
while n >= 0:
    print(fib(n))
    n = int(input('what fib number do u want '))


def actual_fib(n):
    prev = 1
    prev_prev = 1
    for i in range(2, n + 1):

        current = prev + prev_prev
        prev_prev = prev
        prev = current

    return current


n = int(input('what fib number do u want '))
while n >= 0:
    print(actual_fib(n))
    n = int(input('what fib number do u want '))