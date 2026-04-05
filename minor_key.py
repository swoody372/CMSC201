"""
File: minor_key.py
Author: Spencer Woodbury
Date: 3/11/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: This program would display the harmonic minor scale starting at the users note.
"""
# if __name__ == '__main__':

start_note = input('Enter a starting note (C,D flat): ')

# W H W W H H H
musical_notes = ['C', 'D\u266d', 'D', 'E\u266d]', 'E',
                 'F', 'G\u266d', 'G', 'A\u266d', 'A', 'B\u266d', 'B']
print(musical_notes)


# the helper function
def music_notation(starting_note):
    """
    :param starting_note:
    :return: correct note
    """
    if len(starting_note) > 1:
        starting_note.remove(start_note[1])
        correct_note = start_note.split()
        return correct_note


corrected_note = music_notation(start_note)
