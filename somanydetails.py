list_count = []
the_list = ['shit', 'random', 'words']
for i in range(len(the_list)):
    count = 0
    for n in range(len(the_list[i])):
        count += 1
    list_count.append(count)
print(list_count)
