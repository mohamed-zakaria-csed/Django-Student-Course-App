from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def course_home(request):

    return HttpResponse("<h1>Welcome to Course Home Page</h1>")
 
def course_detail(request ,id):
    return HttpResponse(f"<h1>Welcome to Course Detail Page for course id: {id}</h1>")

def render_course_index(request):
    return render(request, 'course/course_global.html')