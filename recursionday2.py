"""
    Binary problem on hw- hint: you don't have to know anything about binary

    recursion = when a function calls itself
    function doesn't end up in an 'infinite loop'
    function(5) -> function(5) -> function(5) -> 'forever'

    what python has done is implemented a RecursionError
        prevents more than a depth of 1000 recursions

    In this class that 'should never happen'

    recursions are terminated with base cases
    base cases - any part of the function that returns before you get to a recursion.
        without base cases you'd also end up in an infinite recursion
    recursive cases - any part of the function that has a recursive call


    Here's an example of a's and b's type of problem:
        what if we want to list ALL combinations of a's and b's of a given length

        len = 1
        a  b

        len = 2
        aa ab ba bb [order matters so ab != ba]

        len = 3
        aaa aab aba abb
        baa bab bba bbb

        len = 4
        aaaa aaab aaba aabb abaa abab abba abbb
        baaa baab baba babb bbaa bbab bbba bbbb

        in order to get the strings of length n, you calculate the strings of length n-1 and then add either
        a or b [to the start or the end]

"""


def as_and_bs(n, current=''):
    if n == 0:
        print(current)
        return  # why do we need this? want this to be a base case
    as_and_bs(n - 1, current + 'a')
    as_and_bs(n - 1, current + 'b')


# what is the total of combinations is 2 ** n
as_and_bs(4, '')

"""
as_and_bs(4,'')
    as_and_bs(3, 'a')
        as_and_bs(2, 'aa')
        as_and_bs(1, 'aaa')
            as_and_bs(0, 'aaaa') -> print aaaa
            as-and_bs(0, 'aaab') -> print aaab
        as_and_bs(1, 'aab')
            as_and_bs(
"""


"""
    What if you want to print out where there ar always more a's than b's
    

"""


# very similar to problem 3 on hw i think
def more_as_than_bs(n, diff_as=0, current=''):
    if n == 0:
        if diff_as >= 0:
            print(current)
        return

    if diff_as >= 0:
        more_as_than_bs(n - 1, diff_as + 1, current + 'a')
        more_as_than_bs(n - 1, diff_as - 1, current + 'b')


more_as_than_bs(6)



"""
    trust the recursions somehow
    this is like the find replace problem
    difference is u need to think about slices
"""


def count_xs(a_string):
    print('starting')
    if not a_string:
        print('empty string returning 0')
        return 0
    if a_string[0].lower() == 'x':
        #      this should return the number of x's that doesn't include
        #        the first letter
        # we return 1 + result because we found an x and want to increment
        count = 1 + count_xs(a_string[1:])
        print(f'Found x, returning {count}, {a_string}')
        return count
    else:
        # we don't add a 1 because it is not a 1 and we call it on the remainder of the string
        # to count the rest of the x's
        print(f'not found calling on {a_string[1:]}')
        count = count_xs(a_string[1:])
        print(f'not found x calling on {count}, {a_string}')
        return count


"""
    you might end up with a typeerror if forget
    typeerror = plus is unsupported between int and nonetype
    
    python specific - 
    at the end of a function that returns nothing, it returns none 
"""

in_string = input('enter a string ')
while in_string != 'quit':
    print(count_xs(in_string))
    in_string = input('enter a string ')


"""
    Matching Parentheses
        (a + b * (c - d))      - valid
        )) a - (( b            - invalid
        ))) a                  - invalid
        () () (()) (()()(()))  - valid
        opens need to match closes and be correct order
    calculate the difference between opens and closes
        steal that from the a's and b's example
    if the thing is an open, then we'll add one to the difference
    if the thing is a close we'll subtract one from the difference
    difference must always be non-negative >= 0
    at the end we expect it to be 0 exactly
"""


def matching_parens(a_string, difference):
    if not a_string:  # if len(a_string) == 0 or if a_string == '':
        return difference

    if difference < 0:
        return -1

    if a_string[0] == '(':
        return matching_parens(a_string[1:], difference + 1)
    elif a_string[0] == ')':
        return matching_parens(a_string[1:], difference - 1)
    else:
        return matching_parens(a_string[1:], difference)


in_string = input('enter a string ')
while in_string != 'quit':
    print(matching_parens(in_string, 0))
    in_string = input('enter a string ')