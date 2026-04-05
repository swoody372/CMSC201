""""
    i was 12 mins late and somehow he got here on time and wrote 100 lines of code

"""
import time

import random
from april30th import merge_sort, insertion_sort

L = []
L.sort()


"""
    quicksort may remind u of mergesort
    
    in quicksort we pick a pivot element
        form two lists (maybe 3)
        less_list (less than the pivot)
        greater_list (greater than the pivot)
        
         p 
        [7 3 9 2 1 5 4 8 7 6]
        less_list = [3, 2, 1, 5, 4, 6]
            notice is that the less_list and greater_list don't always split perfectly in half
            p = 3
            [2, 1] [5, 4, 6]
            2[1] [] ==> [1, 2]
            p = 5 [4] [6]
            [4, 5, 6]
            [1, 2, 3, 4, 5, 6]
        greater_list = [9, 8, 7]
            p = 9
            [8, 7] []
            p = 8 [7] [] ==> [7, 8]
            [7, 8, 9]
             
        
        [1, 2, 3, 4, 5, 6, 7]
        p = 1
        less_list = []
        greater_list = [2, 3, 4, 5, 6, 7]
        
        
"""


def quick_sort(the_list):
    if len(the_list) <= 1:
        return the_list

    pivot = the_list[0]
    less_list = []
    greater_list = []
    # partition process
    for i in range(1, len(the_list)):
        if the_list[i] < pivot:
            less_list.append(the_list[i])
        else:
            greater_list.append(the_list[i])
    print(pivot, less_list, greater_list)
    less_list = quick_sort(less_list)
    greater_list = quick_sort(greater_list)

    return less_list + [pivot] + greater_list


test_qs_list = [random.randint(1, 100) for _ in range(20)]
print(test_qs_list)
qs_sorted = quick_sort(test_qs_list)
print(qs_sorted)
if qs_sorted == sorted(qs_sorted):
    print('it worked bitch')
else:
    print('idk u missing something')


def time_test(sorting_algorithm, list_size):
    new_list = [random.randint(0,100) for _ in range(list_size)]
    start_time = time.process_time_ns()
    sorting_algorithm(new_list)
    end_time = time.process_time_ns()

    print(f'That took {end_time - start_time} to sort using {sorting_algorithm} on a list size of {list_size}')

    for ls in [10, 100, 1000, 10000]:
        time_test(insertion_sort, ls)
        time_test(merge_sort, ls)
# yada yada im missing something


"""
    time complexity / asymptomatic analysis
    
    1 + 2 + 3 + 4 + 5 + ... + (n-1) + n = n(n+1) / 2
    1 + 2     + 3         + 4      + 5     + ... n/2
    n + (n-1) + (n-2) + (n-3) + (n-4) + ... n/2 + 1
    
    
    
    whatever its the gauss sum
    
"""