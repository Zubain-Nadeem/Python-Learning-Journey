students_list = []

class Student:

    def __init__(self , name , roll_no , marks):
        self.name = name 
        self.roll_no = roll_no
        self.marks = marks
    
    def created_student(self):
        student_info = self.name , self.roll_no , self.marks
        students_list.append({student_info})

    def display_all_students(self):
        print(students_list)

    def find_student_by_roll_no(self):
        student_roll_no = int(input("Search Student By Roll No : "))

        for i in students_list:
            if(student_roll_no in students_list):
                print(f"Student Information : {students_list[i]} ")

    def student_result(self):
        
        if (self.marks >= 40) :
            print(f"Student {self.name} is Passed ")
        else:
            print(f'Student {self.name} is Fail ')

    # def check_student(self):
    #     if(self.name , self.roll_no , self.marks in students_list):
    #         print(f'Student Already Exists ')
    #     else:
            
        


student_1 = Student("Zubain" , 33 , 16)
student_2 = Student("Ali" , 31 , 456)
student_1.created_student()
student_1.student_result()
student_2.created_student()

# student_1.find_student_by_roll_no()

print(students_list)
