from django.db import models
from course.models import Course 

class Student(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="First Name")
    last_name = models.CharField(max_length=50, verbose_name="Last Name")
    student_id = models.CharField(max_length=20, unique=True, verbose_name="Student ID")
    age = models.IntegerField(verbose_name="Age")
    major = models.CharField(max_length=100, verbose_name="Major / Specialization")
    
    # Many-to-Many relationship with Course
    enrolled_courses = models.ManyToManyField(
        Course,
        related_name='students',
        verbose_name="Enrolled Courses"
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.student_id})"

    class Meta:
        verbose_name = "Student"
        verbose_name_plural = "Students"
