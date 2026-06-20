from rest_framework import serializers
from .models import Student, Course, Enrollment


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'

class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = '__all__'

def validate_final_grade(self, value):
    if value is not None and (0 <= value <= 100):
        raise serializers.ValidationError("Final grade must be between 0 and 100.")
    return value

def validate(self, data):
    student = data.get('student')
    course = data.get('course')
    if not self.instance:
        if Enrollment.objects.filter(student=student, course=course).exists():
            raise serializers.ValidationError("This student is already enrolled in this course.")
    return data

class EnrollmentDetailSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)
    course = CourseSerializer(read_only=True)

    class Meta:
        model = Enrollment
        fields = '__all__'


class StudentWithCoursesSerializer(serializers.ModelSerializer):
    courses = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = ['id', 'name', 'email', 'enrollment_date', 'courses']

    def get_courses(self, obj):
        enrollments = obj.enrollments.select_related('course').all()
        return [
            {
                'course_id': e.course.id,
                'course_name': e.course.name,
                'credits': e.course.credits,
                'professor': e.course.professor,
                'final_grade': e.final_grade,
            }
            for e in enrollments
        ]


class CourseWithStudentsSerializer(serializers.ModelSerializer):
    students = serializers.SerializerMethodField()
    total_students = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = ['id', 'name', 'credits', 'professor', 'total_students', 'students']

    def get_students(self, obj):
        enrollments = obj.enrollments.select_related('student').all()
        return [
            {
                'student_id': e.student.id,
                'student_name': e.student.name,
                'email': e.student.email,
                'final_grade': e.final_grade,
            }
            for e in enrollments
        ]

    def get_total_students(self, obj):
        return obj.enrollments.count()