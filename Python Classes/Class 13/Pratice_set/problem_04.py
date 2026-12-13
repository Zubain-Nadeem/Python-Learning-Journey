from functools import reduce

l = [ 4 , 54 ,3 , 6454 ,6452, 6464, 8890 , 33531]

def grater(a , b):

    if (a > b):
        return a
    
    return b


print(reduce(grater , l ))
