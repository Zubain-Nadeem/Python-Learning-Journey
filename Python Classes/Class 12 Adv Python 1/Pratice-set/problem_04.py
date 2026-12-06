user_number = int(input("Enter a number for multiplication : "))

multiply_num = [user_number * i for i in range(1 , 11)]

with open("table.txt" , "a") as f :
    f.write(f'Table of {user_number} : {str(multiply_num)}\n')