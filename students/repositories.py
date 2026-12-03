
from .models import Student


class StudentRepository:

    @staticmethod
    def find_all(course=None):
        students = Student.objects.all()

        if course:
            students = students.filter(course__iexact=course)

        return students

    @staticmethod
    def find_by_id(student_id):
        return Student.objects.filter(id=student_id).first()

    @staticmethod
    def save(student_data):
        return Student.objects.create(**student_data)

    @staticmethod
    def update(student, student_data):
        for key, value in student_data.items():
            setattr(student, key, value)

        student.save()
        return student

    @staticmethod
    def delete(student):
        student.delete()
