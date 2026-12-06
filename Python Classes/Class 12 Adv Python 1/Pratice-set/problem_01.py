try:
    with open("file.txt1") as f :
        print(f.read())
        
except Exception as e:
    print(e)
try:
    with open("file.txt2") as f :
        print(f.read())
        
except Exception as e:
    print(e)
try:
    with open("file.txt3") as f :
        print(f.read())
        
except Exception as e:
    print(e)
    
    
print("Thank You")