students = [] # Store Students

# Show Menu
def show_menu():
    print('''
    ===== Student Management System =====

    1. Add Student
    2. Show All Students
    3. Exit
    4. Search Student
    5. Update Student
    6. Delete Student
    ''')

# Add Student
def add_student():
    student_name = input("Enter Student Name : ")
    student_roll_no = input("Enter Student Roll No : ")
    students_marks = int(input("Enter Student Marks : "))
    student_info = {
        "Student Name" : student_name,
        "Student Roll No" : student_roll_no,
        "Student Marks" : students_marks
    }

    students.append(student_info)
    print("Student Added Successfully!")

# Show Students
def show_students():
    if not students:
        print("No Student Found")
    else:
        print('===== Student Records =====')
        for student in students:
            print(f'Student Name : {student["Student Name"]}')
            print(f'Student Roll No : {student["Student Roll No"]}')
            print(f'Student Marks : {student["Student Marks"]}')
            print('---------------------------')

# Search sTudent
def search_student():
    enter_roll_no = input("Enter Student Roll No : ")
    student_found = False
    for student in students:
        students_roll_number_in_list = student["Student Roll No"]
        if(enter_roll_no == students_roll_number_in_list):
            print("Student Information")
            print('---------------------------')
            print(f'Student Name : {student["Student Name"]}')
            print(f'Student Roll No : {student["Student Roll No"]}')
            print(f'Student Marks : {student["Student Marks"]}')
            student_found = True
            break

    if(student_found == False):
            print("Student Not Found !")

# Update Information 
def update_student():
    enter_roll_no = input("Enter Student Roll No : ")
    update_student_found = False
    for student in students:
        students_roll_number_in_list = student["Student Roll No"]
        if(enter_roll_no == students_roll_number_in_list):
            print("Student Information")
            print('---------------------------')
            print(f'Student Name : {student["Student Name"]}')
            print(f'Student Roll No : {student["Student Roll No"]}')
            print(f'Student Marks : {student["Student Marks"]}')
            update_student_found = True
            print("""What Do You Want To Update:
            1 - Student Name
            2 - Student Marks
            """)
            enter_option = int(input("Enter Your Option : "))
            if(enter_option == 1):
                new_name = input("Enter Student Updated Name : ")
                student["Student Name"] = new_name
            elif(enter_option == 2):
                new_marks = int(input("Enter Student Updated Marks : "))
                student["Student Marks"] = new_marks
            else:
                print("Invalid Operator!")
                break

            print("Student Updated Successfully!")
            break
            

    if not update_student_found:
        print("Student Not Found !")

# Delete Student

def delete_student():
    enter_roll_no = input("Enter Student Roll No : ")
    delete_student_found = False
    for student in students:
        students_roll_number_in_list = student["Student Roll No"]
        if(enter_roll_no == students_roll_number_in_list):
            delete_student_found = True 
            delete_student_name = student["Student Name"]
            students.remove(student)
            print(f'Student {delete_student_name} is Deleted')
            break

    if not delete_student_found:
        print("Student Not Found!")

# Main Function
def student_management_system():
    while True:
        show_menu()

        try:
            select_operator = int(input("Enter Operator : "))
        
            if(select_operator == 1):
                add_student()
            
            elif(select_operator == 2):
                show_students()
            
            elif(select_operator == 3):
                print('You Exit The Program !')    
                break

            elif(select_operator == 4):
                search_student()

            elif(select_operator == 5):
                update_student()

            elif(select_operator == 6):
                delete_student()
            
            else:
                print("Invalid Option!")
                continue

        except ValueError:
            print(f"This is not Allow Please select options by number!")
            continue



if __name__ == "__main__":
    student_management_system()