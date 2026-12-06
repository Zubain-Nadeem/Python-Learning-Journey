a = int(input("Enter First Number : "))
b = int(input("Enter Second Number : "))

if(b == 0):
    raise ZeroDivisionError("Hey Our Program is not meant for integer which divide by Zero")

else:
    print(a/b)