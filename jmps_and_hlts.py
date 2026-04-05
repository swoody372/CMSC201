"""
File: jmps_and_hits.py
Author: Spencer Woodbury
Date: 3/29/2024
Section: 20
E-mail: spencew2@umbc.edu
Description: This project is a game of snakes and ladders
"""

import random

GRID_WIDTH = 8
GRID_HEIGHT = 3
DICE_SIDES = 6


# makes list of a "random" map
def generate_random_map(length, the_seed=0):
    """
        :param length - the length of the map
        :param the_seed - the seed of the map
        :return: a randomly generated map based on a specific seed, and length.
    """
    if the_seed:
        random.seed(the_seed)
    map_list = []
    for _ in range(length - 2):
        random_points = random.randint(1, 100)
        random_position = random.randint(0, length - 1)
        map_list.append(random.choices(
            ['nop', f'add {random_points}', f'sub {random_points}', f'mul {random_points}', f'jmp {random_position}',
             'hlt'], weights=[5, 2, 2, 2, 3, 1], k=1)[0])

    return ['nop'] + map_list + ['hlt']


# makes an empty 2D grid based on the list of the random game map
def make_grid(table_size):
    """
    :param table_size: this needs to be the length of the map
    :return: returns a display grid that you can then modify with fill_grid_square (it's a 2d-grid of characters)
    """
    floating_square_root = table_size ** (1 / 2)

    int_square_root = int(floating_square_root) + (1 if floating_square_root % 1 else 0)
    table_height = int_square_root
    if int_square_root * (int_square_root - 1) >= table_size:
        table_height -= 1

    the_display_grid = [[' ' if j % GRID_WIDTH else '*' for j in range(GRID_WIDTH * int_square_root + 1)]
                        if i % GRID_HEIGHT else ['*' for j in range(GRID_WIDTH * int_square_root + 1)]
                        for i in range(table_height * GRID_HEIGHT + 1)]

    return the_display_grid


# fills the grid made
def fill_grid_square(display_grid, size, index, message):
    """
    :param display_grid:  the grid that was made from make_grid
    :param size:  this needs to be the length of the total map, otherwise you may not be able to place things correctly.
    :param index: the index of the position where you want to display the message
    :param message: the message to display in the square at position index, separated by line returns.
    """
    floating_square_root = size ** (1 / 2)
    int_square_root = int(floating_square_root) + (1 if floating_square_root % 1 else 0)
    table_row = index // int_square_root
    table_col = index % int_square_root

    if table_row % 2 == 0:
        column_start = GRID_WIDTH * table_col
    else:
        column_start = GRID_WIDTH * (int_square_root - table_col - 1)

    for r, message_line in enumerate(message.split('\n')):
        for k, c in enumerate(message_line):
            display_grid[GRID_HEIGHT * table_row + 1 + r][column_start + 1 + k] = c


# this function rolls the dice
def roll_dice():
    """
        Call this function once per turn.

        :return: returns the dice roll
    """
    return random.randint(1, DICE_SIDES)


# this is the function for determining the new space after a roll
def new_position(position, roll):
    position += roll

    if position >= len(game_map):
        position -= len(game_map)
    return position


# this function does any math for any score related space
def math(position, score, message):
    message = message.strip()

    if 'add' in message:
        score += int(message[4:len(message)])
    elif 'sub' in message:
        score -= int(message[4:len(message)])
    elif 'mul' in message:
        if score != 0:
            score *= int(message[4:len(message)])
    elif 'nop' in message:
        score += 0
    elif 'jmp' in message:
        score += 0  # will call the function in play_game fcn because it's not a score changer
    elif 'hlt' in message:
        score += 0
    else:
        print('this space somehow is somehow not one of the 6 types')  # one of those messages above should be there

    return score  # please work


# function is called when lands on jump space and the jump position is determined
def jump(position, jump_command):
    jump_command = jump_command.strip()
    position = int(jump_command[4:len(jump_command)])
    return position


# displays the empty grid
def display_grid(the_grid):
    for i in range(len(the_grid)):
        print(''.join(the_grid[i]))
    return the_grid


# displays the grid and plays the game
def play_game(game_map):
    # this makes the empty grid horizontally
    horizontal_grid = make_grid(len(game_map))
    # makes the empty grid in 2D

    # uses display_grid fcn to fill 2D graph with the random map
    for i in range(len(game_map)):
        fill_grid_square(horizontal_grid, len(game_map), i, f'{i}\n{game_map[i]}')  # horizontal grid is updated to 2D
    display_grid(horizontal_grid)

    playing = True
    pos = 0
    score = 0
    while playing:
        if 'hlt' in game_map[pos]:
            playing = False
        elif pos == len(game_map) - 1:
            playing = False
        else:
            dice_roll = roll_dice()

            # pos updates before print
            pos = new_position(pos, dice_roll)

            print(f'Pos: {pos} Score: {score}, instruction {game_map[pos]} Rolled: {dice_roll}')
            # score updates after print i think
            score = math(pos, score, game_map[pos])

            if 'jmp' in game_map[pos]:  # call jump and the next line the jump spot will be the new position
                pos = jump(pos, game_map[pos])
                print(f'Pos: {pos} Score: {score}, instruction {game_map[pos]} Rolled: {dice_roll}')

    print(f'Final Pos: {pos}, Final Score: {score}, Instruction hlt')


if __name__ == '__main__':
    # making the position and seed

    board_and_seed = input('Board Size and Seed: ')
    board_and_seed = board_and_seed.strip()
    board_and_seed = board_and_seed.split(' ')
    x = int(board_and_seed[0])
    y = int(board_and_seed[1])

    # this is the map as a list
    game_map = generate_random_map(x, y)
    play_game(game_map)
