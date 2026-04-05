
rows = int(input('how many rows '))

for i in range(rows):
    print('*', end='')

num = True
if num == False:
    my_key = []
    # for i in range(3):
    key = int(input('enter the key '))
    my_key.append(key)
    my_key.split("-")
    print(my_key)

    # for keyword, i is the index variable, it allows iteration through "range(5)" and range(5) is to be explained
    for i in range(5):
        print("hello there",i)

    # why does it start out at zero? who fucking knows its just what python does

    for i in range(20):
        if i % 7 == 0 or i % 3 == 0:
            print(i, 'is divisible by three or seven')


    word_list = ['frog', '2', 'tree', 'bark']
    print(word_list)

    movie_list = []
    for i in range(7):
        movie = input('Tell me a good movie or at least a movie: ')
        movie_list.append(movie)

    print(movie_list)