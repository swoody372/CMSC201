"""
File: battleship.py
Author: Spencer Woodbury
Date: 4/21/2024
Section: 22
Email: spencew2@umbc.edu
Description: This project creates a game of battleship for two players to play.
"""

# putting the dictionary outside utilizes it best
ships = {'carrier': {'abbrev': 'c',
                     'ship_length': 5
                     },
         'battleship': {'abbrev': 'b',
                        'ship_length': 4
                        },
         'cruiser': {'abbrev': 'cr',
                     'ship_length': 3
                     },
         'submarine': {'abbrev': 's',
                       'ship_length': 3
                       },
         'destroyer': {'abbrev': 'd',
                       'ship_length': 2
                       }
         }


# this function determines the ships start and ending position
def place_ships(player, player_board):
    print(f'Player {player}, prepare to place your fleet.')
    game_board(player_board)

    for key in ships:
        ship_location = input(f'Enter x y coordinates to place the {key}:  ')
        direction = input('Right or Down (r or d): ')
        if len(ship_location) != 3:
            ship_location = input(f'Try again, x y coordinates to place the {key}:  ')
        elif ship_location == 'quit':
            print('place ships terminated.')

        x = int(ship_location[0])  # that is the row
        y = int(ship_location[2])  # and that is the column
        start_pos = (x, y)

        if direction == 'r':
            end_y = y + ships[key]['ship_length'] - 1
            end_pos = (x, end_y)

        elif direction == 'd':
            end_x = x + ships[key]['ship_length'] - 1
            end_pos = (end_x, y)

        elif direction == 'cancel':
            pass  # if there's time let them redo a coordinate if they messed up

        else:
            print('invalid direction, please try again.')

        place_ship(player_board, key, start_pos, end_pos)

    return player_board


# this function makes an empty 2d list of a 10 by 10 grid
def setup_board(x, y):
    the_grid = []
    ROWS = x
    COLS = y

    for i in range(ROWS):
        new_row = []
        for j in range(COLS):
            new_row.append(f'')
        the_grid.append(new_row)
    return the_grid


# this is the function to print a grid in its true form
def game_board(the_grid):
    ROWS = 10
    COLS = 11
    row_labels = []
    for i in range(ROWS):
        row_labels.append(i)
    print("   0    1    2    3    4    5    6    7    8    9")  # annoying top row
    playing = True
    for i in range(len(the_grid)):
        print(row_labels[i], end='  ')
        for j in range(len(the_grid[i])):
            if j != len(the_grid[i]) - 1:
                if the_grid[i][j] != '' and len(the_grid[i][j]) == 1:
                    print(the_grid[i][j], end=' |  ')
                elif the_grid[i][j] != '' and len(the_grid[i][j]) == 2:
                    print(the_grid[i][j], end='|  ')

                else:
                    print(the_grid[i][j], end='  |  ')
            else:
                print(the_grid[i][j])


# this function counts how many spaces are still occupied by a ship
def individual_ship_counter(opp_player_board, ship, abbrev):
    spaces_left = 0
    for i in range(len(opp_player_board)):
        for j in range(len(opp_player_board[i])):
            if opp_player_board[i][j] == abbrev:
                spaces_left += 1

    return spaces_left


# this function determines if the current user's attack hits, misses, or sinks a ship
def register_shot(opp_player_board, attack_board, x, y):
    if opp_player_board[x][y] == '':
        print('miss')
        opp_player_board[x][y] = '-'  # miss symbol
        attack_board[x][y] = '-'

    elif (opp_player_board[x][y] == 'c' or opp_player_board[x][y] == 'b' or opp_player_board[x][y] == 'cr'
          or opp_player_board[x][y] == 's' or opp_player_board[x][y] == 'd'):
        print('hit')

        attack_board[x][y] = 'x'
        opp_player_board[x][y] = 'x'

        for key in ships:
            spaces_left = individual_ship_counter(opp_player_board, key, ships[key]['abbrev'])
            if spaces_left == 0:
                print('you sunk the', key)

                for i in range(len(opp_player_board)):
                    for j in range(len(opp_player_board[i])):
                        if opp_player_board[i][j] == ships[key]['abbrev']:
                            opp_player_board[i][j] = 'o'
                            attack_board[i][j] = 'o'

    elif opp_player_board[x][y] == '-':
        print('you already attacked here')
    else:
        print('something went wrong')

    game_board(attack_board)
    print('\n')
    game_board(opp_player_board)


# this function fill the spaces a ship occupies and tries to identify if there are any invalid spaces
def place_ship(grid, ship, start_pos, end_pos):
    ab_ship = ships[ship]['abbrev']  # to abbreviate it
    invalid_spot = False
    if start_pos[0] != end_pos[0] and start_pos[1] == end_pos[1]:
        # if it is going down
        for i in range(start_pos[0], end_pos[0] + 1):

            if grid[i][start_pos[1]] == '' and not invalid_spot:
                grid[i][start_pos[1]] = ab_ship
            elif grid[i][start_pos[1]] == ab_ship:
                print('already placed a ship there there')
            else:
                invalid_spot = True
        if invalid_spot:
            print('invalid spot, please try again.')
            game_board(grid)

            ship_location = input(f'Enter x y coordinates to place the {ship}:  ')
            direction = input('Right or Down (r or d): ')
            print('length of ship is', ships[ship]['ship_length'])
            print(direction)
            x = int(ship_location[0])  # that is the row
            y = int(ship_location[2])  # and that is the column
            start_pos = (x, y)

            if direction == 'r':
                end_y = y + ships[ship]['ship_length'] - 1
                end_pos = (x, end_y)

            elif direction == 'd':
                end_x = x + ships[ship]['ship_length'] - 1
                end_pos = (end_x, y)

            place_ship(grid, ship, start_pos, end_pos)  # need to fix coords before recursion

    elif start_pos[1] != end_pos[1] and start_pos[0] == end_pos[0]:
        # if it is going right
        for j in range(start_pos[1], end_pos[1] + 1):
            if grid[start_pos[0]][j] == '' and not invalid_spot:
                grid[start_pos[0]][j] = ab_ship
            elif grid[start_pos[0]][j] == ab_ship:
                print('already placed it there')
            else:
                invalid_spot = True
        if invalid_spot:
            print('invalid spot, please try again.')

            ship_location = input(f'Enter x y coordinates to place the {ship}:  ')
            direction = input('Right or Down (r or d): ')
            x = int(ship_location[0])  # that is the row
            y = int(ship_location[2])  # and that is the column
            start_pos = (x, y)

            if direction == 'r':
                end_y = y + ships[ship]['ship_length'] - 1
                end_pos = (x, end_y)

            elif direction == 'd':
                end_x = x + ships[ship]['ship_length'] - 1
                end_pos = (end_x, y)

            place_ship(grid, ship, start_pos, end_pos)

    else:
        print('what did you do')

    # this is all about validation before updating the game board

    game_board(grid)


# this function contains the winning condition by counting all spaces still occupied by ships
def check_win_cond(grid):
    ships_left = 17  # note this is spaces of ships
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == 'x':
                ships_left -= 1

    return ships_left


# the procedure of the game follows this function
def run_game():
    ROWS = 10
    COLS = 11

    # placing ships and printing their boards part
    player_one_board = place_ships(1, setup_board(ROWS, COLS))
    player_two_board = place_ships(2, setup_board(ROWS, COLS))
    print('\n  \n  \n')
    print('here goes nothing')
    game_board(player_one_board)
    print('here goes nothing')
    game_board(player_two_board)

    # here the game starts where they take turns attacking each other
    playing = True
    player_one_attack_board = setup_board(ROWS, COLS)
    player_two_attack_board = setup_board(ROWS, COLS)

    while playing:

        print('\n  \n  \n')

        # player one
        player_one_attack = input('player 1 enter x y coordinates of attack: ')
        x = int(player_one_attack[0])  # that is the row
        y = int(player_one_attack[2])  # and that is the column
        print(x, y)
        register_shot(player_two_board, player_one_attack_board, x, y)

        p2_ships_left = check_win_cond(player_one_attack_board)
        if p2_ships_left == 0:
            playing = False
            print('Player one wins!!!')

        if playing:  # the while loop was being finicky
            # player two turn
            player_two_attack = input('player 2 enter x y coordinates of attack: ')
            x = int(player_two_attack[0])  # that is the row
            y = int(player_two_attack[2])  # and that is the column
            print(x, y)
            register_shot(player_one_board, player_two_attack_board, x, y)

            p1_ships_left = check_win_cond(player_two_attack_board)
            if p1_ships_left == 0:
                playing = False
                print('Player 2 wins!!!')


# the main function that calls the game to run
if __name__ == '__main__':
    run_game()
