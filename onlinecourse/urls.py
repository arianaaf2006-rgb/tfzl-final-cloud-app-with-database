from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('course/<int:course_id>/', views.course_details, name='course_details'),
    path('enroll/<int:course_id>/', views.enroll, name='enroll'),
    path('submit/<int:course_id>/', views.submit, name='submit'),
]
