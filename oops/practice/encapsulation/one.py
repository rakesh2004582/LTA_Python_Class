# 1. Student Information: Create a Student class with private variables __name and __marks. Use getter and setter methods to access and update the marks.

class Student: 
    def __init__(self, name ,marks):
        self.__name=name
        self.__marks=marks

    def get_marks(self):
        return self.__marks
    def get_name(self):
        return self.__name

    def set_marks(self,marks):
        self.__marks=marks
    def set_name(self,name):
        self.__name=name

st1=Student("John", 85)
print("before updating:")
print(st1.get_name())
print(st1.get_marks())

# st1.name="Mike"
# st1.marks=90
st1.set_name("Mike")
st1.set_marks(90)
print("after updating:")
print(st1.get_name())
print(st1.get_marks())