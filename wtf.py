"""
huh

"""

"""
huh
"""


def crying(idk):
    pass


def search_list(a_list, element):
    print('searching for', element)
    for x in a_list:
        if x == element:
            print(element, 'found')
            return True
    print(element, 'not found')
    return False


def create_list(start, stop, step):
    new_list = []
    for i in range(start, stop, step):
        new_list.append(i)
    return new_list


def abcs(n, current):
    if n == 0:
        print(current)
        return

    abcs(n - 1, current + 'a')
    abcs(n - 1, current + 'b')
    abcs(n - 1, current + 'c')


abcs(3, '')
