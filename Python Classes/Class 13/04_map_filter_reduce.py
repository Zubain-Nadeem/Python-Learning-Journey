from functools import reduce


l = [1 , 2 , 4 ,6 ,7]

# Map Example

square = lambda i : i *i
final = list(map(square , l))
print(final)


# Filter Example

def even(n):
    
    if(n%2 == 0):
        return True
    
    return False

only_even = filter(even , l)
print(list(only_even))


# Reduce Example 

def sum(a , b):
    return a + b

add_l = reduce(sum , l)
print(add_l)