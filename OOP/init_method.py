class Student: 
    def __init__(self,matric_number,first_name,last_name):
        self.matric_number = matric_number
        self.first_name = first_name
        self.last_name = last_name

ayo = Student("240115987","Tobi","Asiwajs")
ayo_two = Student("25012345","Tola","Asiwas")
print(f"Ayo's1 Matric Number: {ayo.matric_number}")
print(f"Ayo's2 Matric Number: {ayo_two.matric_number}")
print(ayo.first_name)
print(ayo.last_name)