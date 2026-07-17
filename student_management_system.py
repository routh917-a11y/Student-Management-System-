
#user inputs the keys:values......for now it is null dict
student_grades={ }

#adding the function for add students
def add_student (name,grade):
    student_grades[name]=grade
    print(f'Added student{name}, gets {grade}')


#update a student
def student_update(name,grade):
    if name in student_grades():
        student_grades[name]=grade 
        print(f"{name} marks updated to {grade} ")
    

    else:
        print(f"{name} is not found!! >.< ")


#deleting the student 
def delete_student(name):
    if name in student_grades():
        del student_grades[name]   #:grade]
        print(f'{name} student is susccesfully deleted >.< ')

    else:
        print(f"{name} is not found >.< !! ")


def view_all_students():
    if student_grades:
        for name, grade in student_grades.items():
            print(f"{name}:{grade}")
    
    else:
        print('no student is not found!!')


def main():
    while True:
        print("\n student grade management system ")
        print("1.Add student")
        print("2.update student")
        print("3.delete student")
        print("4.view student")
        print("5.exit")

    
        choice=int(input("enter your operation number:"))

        if choice==1:
            name=input("enter student name: ")
            grade=int(input("enter student grade: "))
            add_student(name,grade)


        elif choice==2:
            name=input("enter student name: ")
            grade=int(input("enter student grade: "))
            student_update(name,grade)



        elif choice==3:
            name=input("enter student name: ")
            delete_student(name)
        

        elif choice==4:
            view_all_students()


        elif choice==5:
            print("programme is closing >.< !!") 
            break

        else:
            raise("what wrong with you!!....enter the valid choice number !")
        



main()
