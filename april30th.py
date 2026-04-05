""""
    insertion sorting


    [10, 7, 12, 9, 3, 5, 18, 2]
    [7, 10, 12, 9, 3, 5, 18, 2] i = 2, nothing to do, 12 is in the right spot
    [7, 9, 10, 12, 3, 5, 18, 2] i = 3, swap 9 two positions
    [3, 7, 9, 10, 12, 5, 18, 2] i = 4
    [3, 5, 7, 9, 10, 12, 18, 2] i = 5
    [3, 5, 7, 9, 10, 12, 18, 2] i = 6, 18 does not need to move
    [2, 3, 5, 7, 9, 10, 12, 18] i = 7, 2 has to be moved all the way to the beginning of the list

"""
import random


def insertion_sort(a_list):
    for i in range(1, len(a_list)):
        cur_ind = i
        while cur_ind > 0 and a_list[cur_ind] < a_list[cur_ind - 1]:
            temp = a_list[cur_ind]
            a_list[cur_ind] = a_list[cur_ind - 1]
            a_list[cur_ind - 1] = temp

            cur_ind -= 1
    return a_list


a_list = [1, 2, 3, 5, 7, 19, 21, 4]
a_list.sort()  # uses merge sort and insertion sort

rand_list = [random.randint(0, 100) for _ in range(20)]
print(rand_list)
insertion_sort(rand_list)
print(rand_list)


"""
    MergeSort
    
    first example is a list of size 8 
    
    MS([3, 20, 8, 17, 15, 2, 4, 1])
    MS([3, 20, 8, 17]) MS([15, 2, 4, 1])
    [3, 20]  [8, 17]
    [3] [20]   [8] [17]
     .          .        # use the dot to compare values
    [3, 20]    [8, 17]
    [3, 8, 17, 20] (sorted the list)
    
    [15, 2, 4, 1]
    [15, 2]  [4, 1]
     .    . 
    [15] [2] [4] [1]
    [2, 15]  [1, 4]
     .   . 
    [2, 15]  [1, 4]
    [1, 2, 4, 15] (sorted list)
    
        .                      .
    [3, 8, 17, 20]  [1, 2, 4, 15]
    [1, 2, 3, 4, 8, 15, 17, 20]

    compare n^2 to n lg(n) <-- will win because lg(n) <<< n
"""


def merge(first_list, second_list):
    first_index = 0
    second_index = 0
    results = []
    while first_index < len(first_list) and second_index < len(second_list):
        if first_list[first_index] < second_list[second_index]:
            results.append(first_list[first_index])
            first_index += 1
        else:
            results.append(second_list[second_index])
            second_index += 1
    for i in range(first_index, len(first_list)):
        results.append(first_list[i])

    for j in range(second_index, len(second_list)):
        results.append(second_list[j])

    return results


def merge_sort(a_list):
    print(a_list)
    if len(a_list) <= 1:
        return a_list
    middle = len(a_list) // 2
    left_side = merge_sort(a_list[0:middle])
    right_side = merge_sort(a_list[middle: len(a_list)])
    return merge(left_side, right_side)


print('ready to merge')
new_list = [random.randint(0, 50) for _ in range(16)]
print(new_list)
new_list = merge_sort(new_list)
print(new_list)

