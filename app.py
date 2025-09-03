class student:
    def __init__(self,name,roll_no, marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks


    def display_result(self):
        print(f"name: {self.name}")
        print(f"roll_no: {self.roll_no}")
        print(f"marks: {self.marks}")
        print(f"Result: {self.calculate_grade()}")
        print()
    def calculate_grade(self):
        if self.marks >=450:
            return "A"
        elif 350 <= self.marks<450:
            return "B"
        else:
            return"C"
student1=student("karthik",23,500)
student2=student("iswarya",24,450)      
student1.display_result()
student2.display_result()

