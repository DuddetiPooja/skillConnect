from django.urls import path
from .views import (
    register,
    login_view,
    logout_view,
    profile_view,
    profile_edit,
    jobs_page,
    freelancer_dashboard,
    recruiter_dashboard,
    apply_job,
    post_job,
    admin_dashboard,
)

app_name = 'accounts'

urlpatterns = [
    path('register/', register, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('profile/', profile_view, name='profile'),
    path('profile/edit/', profile_edit, name='edit_profile'),

    # Frontend Pages
    path('jobs-page/', jobs_page, name='jobs_page'),
    path('freelancer-dashboard/', freelancer_dashboard, name='freelancer_dashboard'),
    path('recruiter-dashboard/', recruiter_dashboard, name='recruiter_dashboard'),
    path('apply-job/', apply_job, name='apply_job'),
    path('post-job/', post_job, name='post_job'),
    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),
]