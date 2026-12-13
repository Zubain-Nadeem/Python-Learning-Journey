from datetime import datetime
expenses = []
expense_id = 0
now = datetime.now()
formate_date_time = now.strftime("%Y-%m-%d %H:%M:%S")

def show_menu():
    print('''
        ===== Personal Expense Tracker =====

        1. Add Expense
        2. View All Expenses
        3. Search Expense
        4. Update Expense
        5. Delete Expense
        6. Total Expenses
        7. Exit
        ''')

def add_expense():
    global expense_id
    global formate_date_time
    expense_title = input("Enter Your Expense Title : (e.g: Lunch) : ").capitalize()
    amount = int(input("Enter Expense Amount : (e.g: 500) : "))
    category = input("Enter Category : (e.g: Food) : ").capitalize()
    expense_id += 1
    expense_details = {
        "ID" : expense_id,
        "Title" : expense_title,
        "Amount" : amount,
        "Category" : category,
        "Date" : formate_date_time
    }

    expenses.append(expense_details)
    print("Expenses Added Successfully")


def view_expenses():

    if not expenses:
        print("No Expense Found!")
    else:
        print("===== All Expenses =====")
        for expense in expenses:
            print(f'ID : {expense["ID"]}')
            print(f'Title : {expense["Title"]}')
            print(f'Amount : {expense["Amount"]}')
            print(f'Category : {expense["Category"]}')
            print(f'Date : {expense["Date"]}')
            print("__________________________________")


def search_expenses():

    try:
        enter_id = int(input("Enter The Expense ID : "))
        expense_found = False

        for expense in expenses:
            existing_expense_id = expense["ID"]
            if(enter_id == existing_expense_id):
                print("Expense Record Found!")
                print(f'ID : {expense["ID"]}')
                print(f'Title : {expense["Title"]}')
                print(f'Amount : {expense["Amount"]}')
                print(f'Category : {expense["Category"]}')
                print(f'Date : {expense["Date"]}')
                expense_found = True
                break

        if not expense_found:
            print("Expenses Not Found !")
    
    except ValueError:
        print("ID Must Be in Number")

def update_expense():
    
    try:
        enter_id = int(input("Enter The Expense ID : "))
        expense_found = False
        
        for expense in expenses:
            existing_expense_id = expense["ID"]
            if(enter_id == existing_expense_id):
                print("Expense Record Found!")
                print(f'ID : {expense["ID"]}')
                print(f'Title : {expense["Title"]}')
                print(f'Amount : {expense["Amount"]}')
                print(f'Category : {expense["Category"]}')
                print(f'Date : {expense["Date"]}')
                expense_found = True

                print('''
                    - 1 — Title
                    - 2 — Amount
                    - 3 — Category''')

                while True:
                    try:
                        enter_option = int(input("Enter option That You Want To Update : Write Option in Number (E.g: 1) : "))
                        if(enter_option == 1):
                            new_title = input("Enter New Title : ").capitalize()
                            expense["Title"] = new_title
                            print("Title Updated")

                        elif(enter_option == 2):
                            new_amount = int(input("Enter New Amount : "))
                            expense["Amount"] = new_amount
                            print("Amount Updated")

                        elif(enter_option == 3):
                            new_category = input("Enter New Category : ").capitalize()
                            expense["Category"] = new_category
                            print("Category Updated")

                        else:
                            print("Invalid Option")
                            continue

                        break

                    except ValueError:
                        print("Please Write The correct Value.")
                        continue
                    
        if not expense_found:
            print("Expenses Not Found !")
            
    except ValueError:
        print("ID Must Be In Number.")



def delete_expense():
    try:
        enter_id = int(input("Enter ID : "))
        expense_found = False

        for expense in expenses:
            existing_ids = expense["ID"]
            if(enter_id == existing_ids):
                print("Expense Found !")
                delete_expense_id = expense["ID"]
                expenses.remove(expense)
                print(f'Expense with this id: {delete_expense_id} is Deleted !')
                expense_found = True
                break
            
        if not expense_found:
            print("Expense Not Found!")
            
    except ValueError:
        print("ID Must Be In Number.")

        
def total_expense():
    
    if not expenses:
        print("Expense Not Found!")
    else:
        total = 0
        
        for expense in expenses:
            total = total + expense["Amount"]
        print(f'Total Expenses : {len(expenses)}')
        print(f'Total Amount : {total}' )
def expense_tracker():

    while True:
        show_menu()

        try:
            enter_operator = int(input("Enter Operator : "))

            if(enter_operator == 1):
                add_expense()

            elif(enter_operator == 2):
                view_expenses()

            elif(enter_operator == 3):
                search_expenses()

            elif(enter_operator == 4):
                update_expense()

            elif(enter_operator == 5):
                delete_expense()
                
            elif(enter_operator == 6):
                total_expense()

            elif(enter_operator == 7):
                print("You Exit The Program")
                break

            else:
                print("Invalid Operator!")

        except ValueError:

            print("Please Wirte The correct Value.")
            continue


if __name__ == "__main__":
    expense_tracker()