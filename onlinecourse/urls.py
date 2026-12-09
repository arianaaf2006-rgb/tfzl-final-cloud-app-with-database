from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('course/<int:course_id>/', views.course_details, name='course_details'),
    path('enroll/<int:course_id>/', views.enroll, name='enroll'),
    path('course/<int:course_id>/submit/', views.submit, name='submit'),
    path('course/<int:course_id>/result/<int:submission_id>/', views.show_exam_result, name='show_exam_result'),
]
