


class Student:
    def __init__(self, rollNo, name, age, course):
        self.rollNo = rollNo
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print("Roll No:", self.rollNo)
        print("Name :", self.name)
        print("Age:", self.age)
        print("Course:", self.course)


students = []
choice = 0

while choice != 5:

     print("1.Add Student")
     print("2.View student")
     print("3.Search Student")
     print("4.Delete Student")
     print("5.Exit")
     choice =int(input("Enter your choice:"))
     if choice==1:
         print("add student")
         rollNo = int(input("Enter Roll No: "))
         name = input("Enter Name: ")
         age = int(input("Enter Age: "))
         course = input("Enter Course: ")
         stud=Student(rollNo,name,age,course)
         students.append(stud)
         print("student added successfully!!!")
     elif choice==2:
         print("View student")


         print("===== ALL STUDENTS =====")
         if not students:
             print("no student found")
         else:
             for student in students:
                 student.display()
     elif choice == 3:
             print("Search student")
             search_roll = int(input("Enter Roll No to search: "))

             found = False

             for student in students:
                 if student.rollNo == search_roll:
                     student.display()
                     print("Found the student")
                     found = True
                     break

             if found == False:
                 print("Student not found!")
     elif choice == 4:
                 print("Delete Student")
                 delete_roll = int(input("Enter roll no to delete: "))

                 found = False

                 for student in students:
                     if student.rollNo == delete_roll:
                         students.remove(student)
                         print("Student deleted successfully!")
                         found = True
                         break

                 if found == False:
                     print("Student not found!")
     elif choice == 5:
        print("Thank you for using Student Management System!")
        break
     else:
        print("Invalid choice")




