"""
File:         FILENAME.py
Author:       Spencer Woodbury
Date:         3/30/2024
Section:      YOUR SECTION NUMBER
E-mail:       USERNAME@umbc.edu
Description:  practice string indexing, traversing, splitting, joining
"""


sentence = input('Enter a string: ')
sentence = sentence.lower()

# part 2B: removing whitespace
stripped_sentence = sentence.strip()
split_sentence = stripped_sentence.split()
new_sentence = ''.join(split_sentence)
print(new_sentence)

# part 2C: traversing the edited string
empty_list = []
count = 0
for i in range(len(new_sentence)):
    empty_list.append(str(count))  # have to make the numbers a string to combine
    empty_list.append(sentence[i])
    count += 1
part_two = ' '.join(empty_list)
print(part_two)

"""
# part 2D: circular rotation check
for i in range[1: len(part_two)]:
    for n in range(len(part_two[i])):
        'what'
"""

# Part 2D: Circular Rotation Check CHATGPT CODE PLEASE CHANGE OR UNDERSTAND IT AND STUFF
rotations = []
for k in range(1, len(stripped_sentence)):
    is_rotation = True
    for i in range(len(stripped_sentence)):
        if stripped_sentence[i] != stripped_sentence[(i + k) % len(stripped_sentence)]:
            is_rotation = False
            break
    if is_rotation:
        rotations.append(k)

# Output the results
if not rotations:
    print("There are no rotations of the string.")
else:
    for rotation in rotations:
        print(f"{sentence} is a rotation with offset {rotation}")

