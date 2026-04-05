"""
File: reach_fib.py
Author: Spencer Woodbury
Date: 3/1/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: This program calculates the nth term of the Fibonacci sequence.
"""

if __name__ == '__main__':

    number_to_exceed = int(input('What number should we exceed? '))

    # F0 & F1 = 1
    F = [1, 1]

    F_of_number = True
    n = 0
    while F_of_number:
        # print(n)
        if n >= 2:  # alternative to list slicing here I think
            fib = F[n - 1] + F[n - 2]
            F.append(fib)
            # print("F is", F)
            # print("fib is", fib)
        else:
            fib = 1
            # print("fib is", fib)
        if fib >= number_to_exceed:
            print(f'F{n} = {fib} which is greater than or equal to {number_to_exceed}')
            F_of_number = False
        n += 1

