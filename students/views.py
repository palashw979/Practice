
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .services import StudentService
from .serializers import StudentSerializer


class StudentListCreateView(APIView):

    def get(self, request):
        course = request.query_params.get('course')

        students = StudentService.get_all_students(course)

        serializer = StudentSerializer(students, many=True)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    def post(self, request):
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            student = StudentService.create_student(
                serializer.validated_data
            )

            return Response(
                StudentSerializer(student).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class StudentDetailView(APIView):

    def get(self, request, student_id):
        student = StudentService.get_student_by_id(student_id)

        if student is None:
            return Response(
                {"message": "Student not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = StudentSerializer(student)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    def put(self, request, student_id):
        student = StudentService.get_student_by_id(student_id)

        if student is None:
            return Response(
                {"message": "Student not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = StudentSerializer(
            student,
            data=request.data
        )

        if serializer.is_valid():
            updated_student = StudentService.update_student(
                student_id,
                serializer.validated_data
            )

            return Response(
                StudentSerializer(updated_student).data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, student_id):
        deleted = StudentService.delete_student(student_id)

        if not deleted:
            return Response(
                {"message": "Student not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )
