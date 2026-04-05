def dumb_ass_old_attempt():
    ROWS = 10
    COLS = 11
    the_grid = []

    new_row = []

    for i in range(COLS):
        new_row.append(' ')
    # print(new_row)
    for i in range(ROWS):
        the_grid.append(list(new_row))

    # trying to print the top part
    top_list = ['   ', 0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    print(len(top_list))
    for i in range(1):
        for j in range(11):
            print(top_list[j], end='  ')
    # print('ok gtfo the way everyting else')
    # rows = 10

    for i in range(ROWS):
        for j in range(COLS):
            if i != 10:
                the_grid[i][0] = i  # will be the vertical ones

            if j != 10:
                pass
                # the_grid[0][j] = j
            # cols = 11
            if j != COLS - 1:
                print(the_grid[i][j], end=' | ')
            else:
                print('', the_grid[i][j])


def version_one():

    the_grid = []  # makes the 2d grid
    ROWS = 10
    COLS = 11

    # version 1
    for i in range(ROWS):
        new_row = []
        for j in range(COLS):
            new_row.append(f'')
        the_grid.append(new_row)
    print(the_grid)


def indexing():
    weird_lists = [[1, 2, 3], [1, 2, 3, 4, 5, 6], [], [2, 3, 4, 5]]
    """
        We always have to check with a list like this whether the index is allowed.
    
    """

    i, j = list(map(int, input("enter two ints ").split()))
    # boilerplate legalism that you need
    if 0 <= i < len(weird_lists) and 0 <= j < len(weird_lists[i]):
        print(weird_lists[i][j])
    else:
        print('That was out of the range')


def version_two():
    ROWS = 10
    COLS = 11

    the_grid = []
    new_row = []

    for j in range(COLS):
        new_row.append('*')

    for i in range(ROWS):
        # have to remember the list keyword otherwise it doesn't make a copy
        # it makes a reference and then all the rows are the same list
        the_grid.append(list(new_row))

    the_grid[2][1] = 'a'
    for row in the_grid:
        print(row)

    for i in range(ROWS):
        for j in range(COLS):
            if j != COLS - 1:
                print(the_grid[i][j], end=' | ')
            else:
                # end == '\n' if we don't specify
                print(the_grid[i][j])
        if i < ROWS - 1:
            print("-" * 18)


if __name__ == '__main__':
    dumb_ass_old_attempt()
