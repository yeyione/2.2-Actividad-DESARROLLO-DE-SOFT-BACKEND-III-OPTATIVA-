from django.db import models

from django.core.validators import MinValueValidator, MaxValueValidator

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    enrollment_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.email})"
    
    class Meta:
        ordering = ['name']

class Course(models.Model):
    name = models.CharField(max_length=100)
    credits = models.PositiveIntegerField()
    professor = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} - {self.professor}"
    
    class Meta:
        ordering = ['name']

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    enrollment_date = models.DateField(auto_now_add=True)
    final_grade = models.FloatField(
        null = True,
        blank = True,
        validators=[
            MinValueValidator(0.0),
            MaxValueValidator(100.0)]
    )

    def __str__(self):
        return f"{self.student.name} -> {self.course.name}"
    
    class Meta:
        unique_together = ('student', 'course')
        ordering = ['enrollment_date']
        
