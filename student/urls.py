from student.views import *
from django.urls import path

app_name='teacher'

urlpatterns=[

    path('register/',user_register,name='register'),
    path('login/',user_login,name='login'),
    path('logout/',user_logout,name='logout'),
    path('home/',home,name='home'),

    ## student modifications and managements
    path('updated_marks/<int:pk>/',updated_marks,name='updated_marks'),
    path('delete_student/<int:pk>/',delete_student,name='delete_student'),
    path('add_student/',add_student,name='add_student'),

]