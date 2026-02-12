from django.urls import path
from . import views

urlpatterns = [
    path('', views.career_page, name='career_page'),
    path('job/<int:job_id>/', views.job_detail, name='job_detail'),
    path('success/', views.success, name='success'),
]
