# Student Management System

class students:
    def __init__(self):
        self.data = {
            1:{
                "name":"Sai",
                "age":19,
                "mail":"sai@gmail.com",
                "class":"12th",
                "gender":"Male",
                "marks":500
            },
            2:{
                "name":"chinni",
                "age":18,
                "mail":"chini@gmail.com",
                "class":"10th",
                "gender":"Female",
                "marks":580
            }
        }
    
    def add_records(self):
        print("Adding Student details")
        
        roll_no = int(input("Enter the roll number"))
        if roll_no not in self.data:
            name = input("Enter the name of the student")
            age = int(input("Enter the age of the student"))
            mail = input("Enter the mail of student")
            classes = input("Enter the class of the student")
            gender = input("Enter the gender of the student")
            marks = input("Enter the marks obtained by the student")
            # self.data.update({roll_no:{"name":name, "age":age, "mail":mail, "class":classes, "gender":gender, "marks":marks}})
            if 0 <= int(marks) <= 600:

                # self.data[roll_no] = {
                #     "name": name,
                #     "age": age,
                #     "mail": mail,
                #     "class": classes,
                #     "gender": gender,
                #     "marks": marks
                # }
                self.data.update({roll_no:{"name":name, "age":age, "mail":mail, "class":classes, "gender":gender, "marks":marks}})
                
                print("Student record added successfully")
                print(self.data[roll_no])
                print(self.data)

            else:
                print("Marks should be between 0 and 600")
        else:
            print("roll number already exists")
    
    def updating_details(self):
        print("Updating the student details")
        roll_no = int(input("Enter the Roll Number"))
        if roll_no in self.data:
            while 1:
                option = int(input('''Enter which of the student details to update
                                1.Update Name.\n
                                2.Update Age.\n
                                3.update mail.\n
                                4.update classes.\n
                                5.gender.\n
                                6.marks.\n
                                7.Exit\n
                                '''
                ))
                if option == 1:
                    name = input("Enter the name of the student")
                    self.data[roll_no]["name"]=name
                elif option == 2:
                    age = int(input("Enter the age of the student to update"))
                    self.data[roll_no]["age"]=age
                elif option==3:
                    mail=input("Enter the new mail")
                    self.data[roll_no]["mail"]=mail
                elif option == 4:
                    classes = input("Enter the new class")
                    self.data[roll_no]["class"] = classes
                elif option == 5:
                    gender = input("Enter the gender")
                    self.data[roll_no]["gender"]=gender
                elif option == 6:
                    marks = int(input("Enter the marks of the student"))
                    self.data[roll_no]["marks"]=marks
                elif option == 7:
                    print("Thank you for updating")
                    break
                else:
                    print("Invalid option")
        else:
            print("Student doesn't exist")

    def student_details(self):
        roll_no = int(input("Enter the roll no of the student"))
        if roll_no in self.data:
            print("Students details")
            print(self.data[roll_no])
        else:
            print("Student doesn't exist")
    
    def percentage(self):
        roll_no = int(input("Enter the roll no of the students"))
        if roll_no in self.data:
            marks=self.data[roll_no]["marks"]
            percentage_s = (int(marks)/600)*100
            print(f"Percentage of the student{self.data[roll_no]["name"]} is {percentage_s}")
            if 85<=percentage_s<=100:
                print("Grade A")
            elif 70<=percentage_s<85:
                print("Grade B")
            elif 50<=percentage_s<70:
                print("Grade D")
            else:
                print("fail")
        else:
            print("Enter the correct roll_no of the student")
    
    # 5. Remove Student
    def remove_student(self):

        roll_no = int(input("Enter roll number to remove: "))

        if roll_no in self.data:

            self.data.pop(roll_no)

            print("Student record removed successfully")

        else:
            print("Student doesn't exist")
    
    def menu(self):
        username = "Sai@345"
        password = "2345@sai"
        
        print("Enter the user details")
        user_name = input("Enter the username")
        if username == user_name:
            pass_word = input("Enter the password")
            if password == pass_word:
                print("Login succesfully")
                while 1:
                    choice = int(input(
                        '''
                        1.Adding records
                        2.Updating student records
                        3.student percentage and grade
                        4.To remove the students
                        '''
                    ))
                    
                    if choice == 1:
                        self.add_records()
                    elif choice == 2:
                        self.updating_details()
                    elif choice == 3:
                        self.percentage()
                    elif choice == 4:
                        self.remove_student()
                    else:
                        print("Thank You")
                        break
            else:
                print("Enter the correct login password")
        else:   
            print("Enter the correct username")

obj = students()
obj.menu()