from django.urls import path
from . import views

urlpatterns = [
    # Maps the root of the app (e.g., /students/) to the student_list view
    path('', views.student_list, name='student_list'),
]
