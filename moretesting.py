

def placing_ships():
    two_dimensional_list_board[0][1] = 'X'  # Hit at position (0, 1)
    two_dimensional_list_board[3][5] = 'O'  # Miss at position (3, 5)
    two_dimensional_list_board[6][6] = 'S'  # Ship at position (6, 6)


def initialize_board():

    the_grid = []  # makes the 2d list
    ROWS = 10
    COLS = 11

    # version 1
    for i in range(ROWS):
        new_row = []
        for j in range(COLS):
            new_row.append(f'')
        the_grid.append(new_row)

    return the_grid


def display_board(board):
    # Print the column headers (grid coordinates)
    print("    0   1   2   3   4   5   6   7   8   9")

    # Print the rows with row numbers and board contents
    for i in range(len(board)):
        # Print the row number
        print(f"{i} |", end=" ")

        # Print each cell in the row
        for j in range(len(board[i])-1):
            print(board[i][j] if board[i][j] != '' else ' ', "|", end=" ")

        # Move to the next row
        print()


def other_way(the_grid):
    ROWS = 10
    COLS = 11
    print("   0    1    2    3    4    5    6    7    8    9")

    row_labels = []
    for i in range(ROWS):
        row_labels.append(i)

    for i in range(len(the_grid)):
        print(row_labels[i], end='  ')
        for j in range(len(the_grid[i])):
            if j != len(the_grid[i]) - 1:
                if the_grid[i][j] != '':
                    print(the_grid[i][j], end=' |  ')
                else:
                    print(the_grid[i][j], end='  |  ')
            else:
                print(the_grid[i][j])


def new_display_grid(the_grid):
    ROWS = 10
    COLS = 11

    print("    0   1    2    3    4   5   6   7   8   9")

    row_labels = [str(i) for i in range(ROWS)]

    for i in range(len(the_grid)):
        print(row_labels[i], end=' ')  # Print the row label
        for j in range(len(the_grid[i])):
            print(the_grid[i][j], end='  |  ')  # Print grid element with separator
        print()  # Move to the next line after printing the row


if __name__ == '__main__':
    two_dimensional_list_board = initialize_board()
    other_way(two_dimensional_list_board)
    print('\n')

    placing_ships()
    print(two_dimensional_list_board[0][1])
    other_way(two_dimensional_list_board)

