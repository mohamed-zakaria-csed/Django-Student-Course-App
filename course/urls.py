
from django.urls import path
from .views import *
urlpatterns = [
   
    path('home/', course_home, name='course_home'),
    path('<int:id>/', course_detail, name='course_detail'),
    path('index/', render_course_index, name='course_index'),

]
