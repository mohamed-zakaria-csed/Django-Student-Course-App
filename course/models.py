from django.db import models

class Course(models.Model):
    name = models.CharField(max_length=100, verbose_name="Course Name")
    code = models.CharField(max_length=10, unique=True, verbose_name="Course Code")
    description = models.TextField(verbose_name="Description", blank=True, null=True)
    duration_hours = models.IntegerField(verbose_name="Duration (Hours)")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Course"
        verbose_name_plural = "Courses"
