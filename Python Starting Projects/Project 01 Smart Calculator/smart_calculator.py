history = []

# Mathematical functions

def add(a , b):
     return a + b
    
def sub(a , b):
     return a - b
    
def multiply(a , b):
     return a * b
    
def divide(a , b):
     return a / b

# Application functions

def show_menu():
    print("___________________________")

    print("Welcome To Smart Calculator")
    
    print("___________________________")

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. History")
    print("6. Exit")
    print("7. Clear History")

def show_history():
    if not history:
        print("No History Available!")
    else:
        print(f'History : {history}')

def clear_history():
    history.clear()
    print("Your History is Clear!")


def calculator():           
    while True:

        show_menu()

        try:
            select_operator = int(input("Enter Operator Number : "))

            if select_operator not in [1 , 2 , 3 , 4 ,5 , 6 , 7]:
                print("Invalid Operator!")
                continue
            
            if(select_operator == 6):
                print("You Exit : Good Buy")
                break

            elif(select_operator == 5):
                    show_history()
                    continue

            elif(select_operator == 7):
                clear_history()
                continue
            
            number_1 = float(input("Enter First Number : "))
            number_2 = float(input("Enter Second Number : "))
        
            if(select_operator == 1):
                result = add(number_1 , number_2)
                print(f"Result of {number_1} + {number_2} = {result}")
                history.append(f"{number_1} + {number_2} = {result}")
        
            elif(select_operator == 2):
                result = sub(number_1 , number_2)
                print(f"Result of {number_1} - {number_2} = {result}")
                history.append(f"{number_1} - {number_2} = {result}")
        
            elif(select_operator == 3):
                result = multiply(number_1 , number_2)
                print(f"Result of {number_1} * {number_2} = {result}")
                history.append(f"{number_1} * {number_2} = {result}")
        
            elif(select_operator == 4):
        
                if(number_2 == 0):
                    print("Error : Cannot Divide By ZERO.")
                else: 
                    result = divide(number_1 , number_2)
                    print(f"Result of {number_1} / {number_2} = {result}")
                    history.append(f"{number_1} / {number_2} = {result}")
        
            ask_user = input("Do you want to continue : yes / no : ")
            ask_user = ask_user.lower()
        
            if(ask_user == "no"):
                print("Thanks For Using Good Buy !")
                break


        except ValueError:
            print('You are trying to put wrong value its only except Number !')
            continue


if __name__ == "__main__":
    calculator()
