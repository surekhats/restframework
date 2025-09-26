from django.urls import path,include
from.import views



urlpatterns = [
    path('',views.demo,name='demo'),
    path('demo2/',views.demo2,name='demo2'),
    path('person/',views.person_details,name='person'),
    path('path1/',views.student_details,name='path1'),
    path('path2/',views.add_student,name='path2'),
    path('path3/',views.patient,name='path3'),
    path('path4/',views.doctor,name='path4'),
    path('path5/',views.add_patient,name='path5'),
    path('path6/',views.course_list,name='path6'),
    path('course_students/<int:id>/',views.Course_students,name='course_students'),

]