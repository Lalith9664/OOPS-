class Student:
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.__marks=[]
        for m in marks:
            if m<0 or m>100:
                raise ValueError("Invalid Marks")
            self.__marks.append(m)
    def total_marks(self):
        return sum(self.__marks)
    def average(self):
        return self.total_marks()/len(self.__marks)
    def grade(self):
        avg=self.average()
        if avg>=90:
            return 'A'
        elif avg>=80:
            return 'B'
        elif avg>=70:
            return 'C'
        elif avg>=60:
            return 'D'
        else:
            return 'F'
student1=Student("Lalith",1,[80,90,100,80,75])
print("Total Marks",student1.total_marks())
print("Average",student1.average())
print("Grade",student1.grade())
student2=Student("Vijay",2,[80,90,70,85,75])
print("Total Marks",student2.total_marks())
print("Average",student2.average())
print("Grade",student2.grade())
student3=Student("Asif",3,[70,80,100,80,75])
print("Total Marks",student3.total_marks())
print("Average",student3.average())
print("Grade",student3.grade())