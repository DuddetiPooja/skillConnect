from django.urls import path
from . import views

app_name = 'jobs'

urlpatterns = [
    path('', views.job_list, name='job_list'),

    path('job/<int:job_id>/', views.job_detail, name='job_detail'),
    path('job/create/', views.create_job, name='job_create'),
    path('job/<int:pk>/apply/', views.apply_job, name='apply_job'),
    path('job/<int:job_id>/applicants/', views.job_applicants, name='job_applicants'),

    path('recruiter/dashboard/', views.recruiter_dashboard, name='recruiter_dashboard'),
    path('freelancer/dashboard/', views.freelancer_dashboard, name='freelancer_dashboard'),

    # 🔥 NEW
    path(
        'application/<int:app_id>/<str:status>/',
        views.update_application_status,
        name='update_application_status'
    ),
    path(
    'job/<int:job_id>/delete/',
    views.delete_job,
    name='delete_job'
),
path("application/<int:app_id>/<str:status>/",
     views.update_application_status,
     name="update_application_status"),
]
