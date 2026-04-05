"""
talking about hex again

bin  dec hex
0000 0 0
0001 1 1
0010 2 2
0011 3 3
0100 4 4
0101 5 5
0110 6 6
0111 7 7
1000 8 8
1001 9 9
1010 10 a/A
1011 11 b/B
1100 12 c/C
1101 13 d/D
1110 14 e/E
1111 15 f/F

reminder if you want to enter a number in x
0x[the number]
ac12 = hex number and legal variable name
0xac12 not allowed to start a variable with a number
0x[hex]
0b[0s and 1s]

how do we convert from hex to decimal?

    hard way:
    0xd4af
    15 + 10 *16 + 4 *16^2 + 13 *16^3

    0x9c
    1001 1100
    4+8+16+128 =156
    9*16+12 = 156 checks out

decimal to hex:
    algorithm to convert from decimal to hex
    until number == 0
    mod by 16 ==> convert into a digit
    divide by 16

    you can always convert to binary and then use the table

    783 to hex
    783 to binary

    783 / 2 = 391 / 2 = 195 / 2 = 97 / 2 = 48 / 2 = 24 / 2 = 12 / 2 = 6 / 2 = 3 / 2 = 1
    0011 0000 1111
    0x30f

    783 % 16 on paper
        = 15 ==> f
    783 / 16 = 48
    48 % 16 = 0
    48 / 16 = 3
    last digit is 3
    0x30f

"""


def number_into_hex(the_num):
    hexits = {
        0: '0', 1: '1', 2: '2', 3: '3', 4: '4',
        5: '5', 6: '6', 7: '7',
        8: '8', 9: '9', 10: 'a', 11: 'b',
        12: 'c', 13: 'd', 14: 'e', 15: 'f'}

    result = ''

    if the_num == 0:
        return '0x0'

    while the_num != 0:
        current_digit = the_num % 16
        result = hexits[current_digit] + result
        the_num //= 16
    return '0x' + result


"""
x = int(input('What number to convert? '))
while x != -1:
    print(number_into_hex(x), hex(x))
    x = int(input('What number to convert? '))
"""

"""
    2d lists!!!! 
    
    a list with lists inside it
    
    
"""

weird_lists = [[1, 2, 3], [1, 2, 3, 4, 5, 6, [], [2, 3, 4, 5]]]

"""
always have to check with a list like this whether the index is allowed
"""

i, j = list(map(int, input('enter two ints ').split()))
# boilerplate legalism that you need
if 0 <= i < len(weird_lists) and 0 <= j < len(weird_lists[i]):
    print(weird_lists[i][j])
else:
    print('that was out of the range')

# how do you create a 2d grid?

the_grid = []
ROWS = 3  # 2d lists are indexed by rows and then columns
COLS = 5


# version 1
for i in range(ROWS):
    new_row = []  # correct place
    for j in range(COLS):
        new_row.append(f'({i+1}, {j+1})')
    the_grid.append(new_row)
for row in the_grid:
    print(row)

# version 2
the_grid = []
new_row = []

for j in range(COLS):
    new_row.append('*')

for i in range(ROWS):
    the_grid.append(list(new_row))

# to display a 2d list
for i in range(ROWS):
    for j in range(COLS):
        if j != COLS - 1:
            print(the_grid[i][j], end=' | ')
        else:
            # end == '\n' if we dont specify
            print(the_grid[i][j])
    print('-' * 18)

""" 
if the user enters coordinates then always check if they're valid 
"""

in_string = input('enter row and col separated by a space ')
str_values = in_string.split()
if len(str_values) == 2:
    print('good')
    row = int(str_values[0]) - 1
    col = int(str_values[1]) - 1  # doing this to make 1 the start instead of 0 if that makes sense

    # once you do all this input validation it's time to check if in bounds

    if 0 <= row < ROWS and 0 <= col < COLS:
        print('that is in bounds')
        print(the_grid[row][col])  # for battleship would still mean to check for other ships and stuff etc
    else:
        print('The row and col were invalid in some way')
else:
    print('bad  :( ')

"""
    multidimensional dictionaries
"""

students = {'ab12345': {'Name': 'Eric H',
                        'Grades': [1, 2, 3, 4, 5],
                        'email': 'eric8',
                        'random': 8743
                        },
            'cd23232': {'Name': 'Alice',
                        'Grades': [3, 4, 5, 5, 6],
                        'email': 'alice2',
                        'random': 3848743
                        },
            }

student_id = input('enter a student id: ')
if student_id in students:
    print(students[student_id]['Grades'])
