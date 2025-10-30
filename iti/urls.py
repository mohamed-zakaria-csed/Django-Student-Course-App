from django.contrib import admin
from django.urls import path, include 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Include student app URLs under the path /students/
    path('students/', include('student.urls')), 
]
