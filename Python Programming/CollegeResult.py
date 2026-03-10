# College Result Management
#Teachers enter marks, calculate CGPA

class Student:
    def enter_details(self):
        self.name=input("Enter Student Name:")
        self.roll=input("Enter Roll Number:")
    def enter_marks(self):
        print("\nEnter Marks for Subjects:")
        self.m1=int(input("Mathematics:"))
        self.m2=int(input("English:"))
        self.m3=int(input("Java:"))
        self.m4=int(input("Python:"))
        self.m5=int(input("Machine Learning:"))
    def calculate_cgpa(self):
        total=self.m1+self.m2+self.m3+self.m4+self.m5
        percentage=total/5
        self.cgpa=percentage/9.5
    def show_result(self):
        print("Name:",self.name)
        print("Roll No:",self.roll)
        print("CGPA:",round(self.cgpa, 2))
s1 = Student() 
s1.enter_details()
s1.enter_marks()
s1.calculate_cgpa()
s1.show_result()    