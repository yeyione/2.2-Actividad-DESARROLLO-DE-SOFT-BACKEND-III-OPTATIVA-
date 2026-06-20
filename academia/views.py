from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Avg, Count
 

from .models import Student, Course, Enrollment
from .serializers import (
    StudentSerializer,
    CourseSerializer,
    EnrollmentSerializer,
    EnrollmentDetailSerializer,
    StudentWithCoursesSerializer,
    CourseWithStudentsSerializer,
)

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get_queryset(self):
        queryset = Student.objects.all()
        name = self.request.query_params.get('name')
        if name:
            queryset = queryset.filter(name__icontains=name)
        return queryset

    @action(detail=True, methods=['get'], url_path='courses')
    def courses(self, request, pk=None):
        student = self.get_object()
        serializer = StudentWithCoursesSerializer(student)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='high-achievers')
    def high_achievers(self, request):
        students = (
            Student.objects.annotate(avg_grade=Avg('enrollments__final_grade'))
            .filter(avg_grade__gt=90)
            .order_by('-avg_grade')
        )
        data = []
        for s in students:
            data.append({
                'id': s.id,
                'name': s.name,
                'email': s.email,
                'average_grade': round(s.avg_grade, 2),
            })
        return Response(data)


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    @action(detail=True, methods=['get'], url_path='students')
    def students(self, request, pk=None):
        course = self.get_object()
        serializer = CourseWithStudentsSerializer(course)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='popular')
    def popular(self, request):
        courses = (
            Course.objects.annotate(student_count=Count('enrollments'))
            .filter(student_count__gt=5)
            .order_by('-student_count')
        )
        data = []
        for c in courses:
            data.append({
                'id': c.id,
                'name': c.name,
                'credits': c.credits,
                'professor': c.professor,
                'student_count': c.student_count,
            })
        return Response(data)


class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.select_related('student', 'course').all()

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return EnrollmentDetailSerializer
        return EnrollmentSerializer