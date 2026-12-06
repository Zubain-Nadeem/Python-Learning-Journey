l = [1 , 3 ,5 ,534 ,53421]
# index = 0

# for item in l:
#     print(f'At the index {index} the item is {item}')
#     index += 1

# This can be simplified with Enumerate

for index , item in enumerate(l):
    print(f'At the index {index} the item is {item}')