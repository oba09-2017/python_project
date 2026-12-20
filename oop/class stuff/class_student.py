from class_person import Person
class Student(Person):
    def __init__(self, name, age, skin_color, hobbies, grade, best_subject, worst_subject ):
        super().__init__(name, age, skin_color, hobbies)

        self.best_subject = best_subject
        self.worst_subject = worst_subject



student1 = Student("oba", "8", "brown", ["Football", "Reading", "Game"], "2ndc_class", "math", "irish")
print(student1.name, student1.age)
