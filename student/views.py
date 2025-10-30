from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from .models import Student

# View function to fetch all students and render the list template
def student_list(request: HttpRequest) -> HttpResponse:
    
    # Retrieve all students, prefetching related courses for performance
    students = Student.objects.all().prefetch_related('enrolled_courses')
    
    context = {
        'page_title': 'Students List',
        'students': students
    }
    
    # Render the HTML template
    return render(request, 'student/student_list.html', context)
