class Course:
    total_courses = 0
    min_duration = 1
    def __init__(self, title, duration):
        self.title = title
        self.duration = duration
        self.enrolled_students = []
        Course.total_courses += 1
        if not Course.is_valid_duration(duration):
            print(f"Invalid duration for course '{title}'")
            return
        if duration < Course.min_duration:
            print(f"Duration is less than minimum allowed ({Course.min_duration})")
            return
    def enroll_student(self, student_name):
        self.enrolled_students.append(student_name)
        print(f"{student_name} enrolled in {self.title}")
    @classmethod
    def update_min_duration(cls, new_duration):
        cls.min_duration = new_duration
        print(f"Minimum course duration updated to {new_duration}")
    @staticmethod
    def is_valid_duration(duration):
        if duration <= 0:
            return False
        if duration > 1000:
            return False
        return True
    
    def display(self):
        print(f"Course: {self.title}")
        print(f"Duration: {self.duration}")
        print(f"Students: {self.enrolled_students}")
        print("-" * 30)
c1 = Course("Python Basics", 10)
c2 = Course("Data Science", 50)
c3 = Course("AI Advanced", 200)
print("Total Courses Created:", Course.total_courses)
c1.enroll_student("Sumanth")
c1.enroll_student("Ravi")
c2.enroll_student("Ramu")
c1.display()
c2.display()
Course.update_min_duration(20)
c4 = Course("Short Course", 10)
print("Is 15 valid", Course.is_valid_duration(15))
print("Is -5 valid", Course.is_valid_duration(-5))
print("Is 2000 valid", Course.is_valid_duration(2000))