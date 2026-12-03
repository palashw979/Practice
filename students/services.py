
from .repositories import StudentRepository


class StudentService:

    @staticmethod
    def get_all_students(course=None):
        return StudentRepository.find_all(course)

    @staticmethod
    def get_student_by_id(student_id):
        return StudentRepository.find_by_id(student_id)

    @staticmethod
    def create_student(student_data):
        return StudentRepository.save(student_data)

    @staticmethod
    def update_student(student_id, student_data):
        student = StudentRepository.find_by_id(student_id)

        if student is None:
            return None

        return StudentRepository.update(student, student_data)

    @staticmethod
    def delete_student(student_id):
        student = StudentRepository.find_by_id(student_id)

        if student is None:
            return False

        StudentRepository.delete(student)
        return True
