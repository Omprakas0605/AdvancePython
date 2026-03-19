class StudentGradeManagement:
    def __init__(self):
        self.grades={}
    def add_grade(self,sid,grade):
        try:
            if sid in self.grades:
                raise Exception("Student ID already exists")
            if grade=="":
                raise Exception("Grade cannot be empty")
            grade=int(grade)
            self.grades[sid]=grade
            print("Grade added successfully")
        except ValueError:
            print("Type Mismatch: Grade must be a number")
        except Exception as e:
            print("Error:",e)
    def update_grade(self,sid,grade):
        try:
            if sid not in self.grades:
                raise Exception("Invalid Student ID")
            grade=int(grade)
            self.grades[sid]=grade
            print("Grade updated successfully")
        except ValueError:
            print("Type Mismatch: Grade must be numeric")
        except Exception as e:
            print("Error:",e)
    def delete_grade(self,sid):
        try:
            if sid not in self.grades:
                raise Exception("Student ID not found")
            del self.grades[sid]
            print("Student record deleted")
        except Exception as e:
            print("Error:",e)
    def display(self):
        try:
            if len(self.grades)==0:
                raise Exception("No records available")
            for sid, grade in self.grades.items():
                print("Student ID:", sid, "Grade:",grade)
        except Exception as e:
            print("Error:",e)
obj=StudentGradeManagement()
while True:
    print("\n1.Add Grade")
    print("2.Update Grade")
    print("3.Delete Grade")
    print("4.Display Grades")
    print("5.Exit")
    ch = input("Enter choice: ")
    if ch=="1":
        sid=input("Enter Student ID: ")
        grade=input("Enter Grade: ")
        obj.add_grade(sid, grade)
    elif ch=="2":
        sid=input("Enter Student ID: ")
        grade=input("Enter new Grade: ")
        obj.update_grade(sid, grade)
    elif ch=="3":
        sid=input("Enter Student ID to delete: ")
        obj.delete_grade(sid)
    elif ch=="4":
        obj.display()
    elif ch=="5":
        break
    else:
        print("Invalid choice")