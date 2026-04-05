"""
there are two types of sorting that we'll do in class


one is linear searching on an unsorted list
scanning through the list element by element

let's say that the list is size = n

worst case: linear search can take up to n "steps"
in the best case: we take about 1 step.
the average case: takes about n/2 steps on average


"""


def look_for_element(my_list, the_element):
    for i in range(len(my_list)):
        if my_list[i] == the_element:
            return True

    return False


"""
    what if the list is sorted? Is there a better way to find elements?
        0   1  2  3  4  5    6   7   8   9   10  11  12
    ex: [1, 3, 5, 8, 9, 12, 15, 20, 31, 32, 37, 50, 53] n = 13 things
    
     0   1    2   3   4   5
    [20, 31, 32, 37, 50, 53] n = 6  use n // 2   6//2 = 3
    
    
    [20, 31, 32]  n = 3, 3//2 == 1
    find 31 and we're good
    
             0  1   2  3    4   5   6   7   8 
    ex 2:   [2, 8, 10, 15, 17, 21, 25, 31, 77] look for 13 
    n = 9
    9//2 = 4   13< 17 so low half
    
    0   1   2  3 
    [2, 8, 10, 15]  n = 4 // 2 == 2
    check 10 < 13 go up
    
    [15] n = 1 // 2 == 0
    return False
    
"""


def binary_search(the_list, the_element):
    print(the_list)
    if not the_list:
        return False
    elif len(the_list) == 1:
        return the_list[0] == the_element

    middle_index = len(the_list) // 2
    if the_element == the_list[middle_index]:
        return True
    elif the_element < the_list[middle_index]:
        return binary_search(the_list[0:middle_index], the_element)
    else:
        return binary_search(the_list[middle_index:], the_element)

"""
    how many steps does this take?
    len 100 ==> 50 ==> 25 ==> 12 ==> 6 ==> 3 ==> 1 (the end)   
    "6 steps" for a list of about size 100
    400 ==> 200 ==> 100 ==> 6 more steps   so  8 steps for list of size 400
    
    its the number of times you can divide by 2 until you reach approx 1
    
    n / (2 * 2 * 2 * ... * 2) ~= 1
    n / 2^steps ~= 1
    n ~= 2^steps
    
    lg = log_2  (common)
    ln = log_e  (rare)
    log = log_10  (occasional) 
    
    lg(n) ~ steps 
    
"""

import random

my_list = [random.randint(0, 50) for _ in range(20)]
my_list.sort()

# need a sorted list to run binary search

print(my_list)
x = int(input('what element to search for: '))
print(binary_search(my_list, x))


"""
    sorting lists is something you'll find yourself doing a lot
    
    bubble sort is kinda useless but we still have to learn it
        it simply
        
    [4, 9, 2, 5, 6, 1, 8]
    bubble sort scans through the list and exchanges any two adjacent elements that are out of order
    [4, 9, 2, 5, 6, 1, 8]
    4 < 9 do nothing
    9 < 2? nope, out of order, swap
    [4, 2, 9, 5, 6, 1, 8]
    9 < 5 ? false, swap
    [4, 2, 5, 9, 6, 1, 8]
    9<6 false
    [4,2,5,6,9,1,8]
    9<1 false
    [4,2,5,6,1,9,8]
    9<8 false
    [4, 2, 5, 6, 1, 8, 9] just moved the max to the end so do it again!
    
    [2,4,5,6,1,8,9]
    [2,4,5,6,1,8,9]
    [2,4,5,1,6,8,9] 
    again and again i think you get the idea
  
"""


def bubble_sort(the_list):
    swapped = True
    while swapped:
        swapped = False
        for i in range(len(the_list)):
            if the_list[i] > the_list[i+1]:
                temp = the_list[i]
                the_list[i] = the_list[i+1]
                the_list[i+1] = temp
                swapped = True

        return the_list

"""
    selection sort - find min sort
"""


def selection_sort(the_list):
    # notice there's not really any choices
    for i in range(len(the_list)):
        min_index = i
        for j in range(i, len(the_list)):
            if the_list[j] < the_list[min_index]:
                min_index = j
        temp = the_list[min_index]
        the_list[min_index] = the_list[i]
        the_list[i] = temp

    return the_list


