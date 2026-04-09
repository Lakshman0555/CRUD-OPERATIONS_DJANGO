from django.urls import path
from .views import Delete_Student, EditStudent, Home,Add_student

urlpatterns = [
    path('',Home.as_view(),name='home'),
    path('add-student/', Add_student.as_view(), name='add-student'),
    path('delete-student/',Delete_Student.as_view(), name='delete-student'),
    path('edit-student/<int:id>/',EditStudent.as_view(),name='edit-student')
]
