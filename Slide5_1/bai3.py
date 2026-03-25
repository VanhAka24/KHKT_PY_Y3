class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age) 
        self.student_id = student_id
        
    def study(self):
        print(f"Sinh viên {self.name} (Mã SV: {self.student_id}) đang ôn tập lập trình Python.")

sv = Student("Nguyễn Văn A", 20, "VJU1234")
sv.study()