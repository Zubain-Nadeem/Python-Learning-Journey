l = [3 , 6 , 53 , 5 ,25 , 89 , 4 , 20]

def divide(n):
    
    if(n % 5 == 0):
        return True
    return False

divide_by_five = filter(divide , l)

print(list(divide_by_five))