"""
File: carmen_start.py
Author: Spencer Woodbury
Date: 5/13/2024
Section: 20
E-mail: spencew2@umbc.edu
Description: This project is a game of Catch Carmen. Search places, look for clues,
 talk to people, to find Carmen Sandiego.
"""
# do not remove the import json [you may delete this comment]
import json


# This function loads the pre-made game dictionary
def load_game(game_file_name):
    """
    :param game_file_name: a string with the game file name
    :return: a dictionary with the game data, or empty if the game file doesn't exist.
    """

    try:
        game = {}
        with open(game_file_name) as game_file:
            game = json.loads(game_file.read())
    except FileNotFoundError:
        print('That file does not exist. ')
        return None

    return game


# Some things are added to dictionary to prevent later KeyErrors
def build_world(locations, people, clues):
    for name in people:
        people[name]['talked-to'] = False

    for location in locations:
        locations[location]['visited'] = False

    for clue in clues:
        clues[clue]['displays'] = False  # actual clue should not be displayed until investigated, even if unhidden

# This is the recursion function that traces paths to see if player can travel to a certain location
def can_go_rec(start, end, locations, visited):

    path = []

    if start == end:
        return [end]  # this is for if we have reached the end

    visited.append(start)

    if locations[start]['starts-locked']:   # for if something is locked
        return path

    if locations[end]['starts-locked']:  # you have not unlocked the intended destination
        return path

    for next_location in locations[start]['connections']:
        if next_location not in visited:
            path = can_go_rec(next_location, end, locations, visited)
            if path:
                return [start] + path

    return path


# Helper function for recursion function to determine if a location has already been looped/accounted for
def can_go(start, end, locations):
    visited = [start]  # you have obviously visited the country you are standing in
    return can_go_rec(start, end, locations, visited)


# This function enables player to unlock locations, people, clues to interact with by entering people dictionary
def talk_to_person(command, current_loc, locations, people, clues):

    valid_name = False
    for name in people:
        if name.lower() in command:
            valid_name = True
            current_person = name

            if current_loc == people[current_person]['location']:
                people[name]['talked-to'] = True  # adds to dictionary that someone is spoken to
                print(people[current_person]['conversation'])

                if people[current_person]['unlock-locations']:  # note only one location at once can be unlocked I think
                    for i in people[current_person]['unlock-locations']:
                        locations[i]['starts-locked'] = False

                if people[current_person]['unlock-people']:
                    for j in people[current_person]['unlock-people']:
                        people[j]['starts-hidden'] = False

                if people[current_person]['unlock-clues']:
                    for k in people[current_person]['unlock-clues']:
                        clues[k]['starts-hidden'] = False
            else:
                print(
                    'this person is not at your current location')
    if not valid_name:
        print('not a person in the dictionaries, maybe you made a typo')


# This function searches for specified clue and prints out if in right location
def investigate_location(action, current_location, locations, people, clues):

    for name in people:   # so maybe they're investigating a persons clue?
        if name.lower() in action:  # if there is a persons name in the string action
            current_person = name   # set as person investigating maybe
            if current_location == people[current_person]['location']:  # alternative to 'talking' to someone
                talk_to_person(action, current_location, locations, people, clues)

    no_clue = 0
    for possible_clue in clues:

        if possible_clue.lower() in action:
            current_clue = possible_clue

            if current_location == clues[current_clue]['location']:
                print(clues[current_clue]['clue-text'])

                if clues[current_clue]['unlock-locations']:
                    unlocked_locations = clues[current_clue]['unlock-locations']
                    for unlocked_location in unlocked_locations:
                        locations[unlocked_location]['starts-locked'] = False

                if clues[current_clue]['unlock-people']:
                    unlocked_people = clues[current_clue]['unlock-people']
                    for unlocked_person in unlocked_people:
                        people[unlocked_person]['starts-hidden'] = False

                clues[current_clue]['displays'] = True
            else:
                no_clue += 1
    if no_clue == 1:
        print('that clue is not in this location')


# To condense the player action commands, this function contains the display commands
def display_functions(player_action, game, current_location):
    if 'display' in player_action.lower() and 'locations' in player_action.lower():
        for location in game['locations']:
            print(location)  # I believe only needs to list the location names

    elif 'display' in player_action.lower() and 'clues' in player_action.lower():
        # displays all the NON-hidden clues of the current location
        # these are only things classified as clues in the clues dictionary
        for clues in game['clues']:
            if game['clues'][clues]['location'] == current_location:
                if game['clues'][clues]['displays']:
                    print(clues, game['clues'][clues]['clue-text'])
                else:
                    print(clues)
            else:
                print('there are no non-hidden clues in this current location')

    elif 'display' in player_action.lower() and 'people' in player_action.lower():

        for name in game['people']:
            if game['people'][name]['location'] == current_location:

                if game['people'][name]['talked-to']:
                    print(name, game['people'][name]['conversation'])
                else:
                    print(name, 'not spoken to yet')


# This is the game function that runs the game
def carmen_sandiego(game_file_name):
    game = load_game(game_file_name)
    if not game:  # if the game dictionary is empty the file didn't exist, we can return here, base case
        return 0

    current_location = game['starting-location']

    build_world(game['locations'], game['people'], game['clues'])  # initialize stuff

    print(f'you are at: {current_location}')
    carmen_count = 1
    playing = True
    while playing:
        player_action = input('what would you like to do? ')

        if carmen_count == 3:
            print('you could not find carmen, you lose.')
            playing = False

        if player_action.lower() == 'quit' or player_action.lower() == 'exit':
            print('player has ended the game.')
            playing = False

        elif 'display' in player_action.lower():
            display_functions(player_action, game, current_location)

        elif 'go' in player_action.lower() or 'travel' in player_action.lower():

            for location in game['locations']:
                if location.lower() in player_action:
                    destination = location
                    if can_go(current_location, destination, game['locations']):
                        current_location = destination
                        print('you have traveled to', current_location)
                        game['locations'][current_location]['visited'] = True
                    else:
                        print('you are unable to travel to', destination)

        elif 'talk' in player_action.lower():
            talk_to_person(player_action, current_location, game['locations'], game['people'], game['clues'])

        elif 'investigate' in player_action.lower():
            investigate_location(player_action, current_location, game['locations'], game['people'], game['clues'])

        # the only win condition
        elif player_action.lower() == 'catch carmen':
            if game['locations'][current_location]['carmen']:
                print('You have caught Carmen Sandiego! You win the game!')
                playing = False
            else:
                if carmen_count != 3:
                    print('yeah carmen sandiego is not here')
                    carmen_count += 1

        else:
            print('invalid player action, please try again')


# Main function that calls the game load function and main game
if __name__ == '__main__':
    game_file_name = input('Which game do you want to play? ')    # game is named as carmen1.game
    carmen_sandiego(game_file_name)

