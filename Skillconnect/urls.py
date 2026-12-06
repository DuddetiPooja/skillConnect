from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from accounts.views import home

urlpatterns = [
    path('admin/', admin.site.urls),

    # Home
    path('', home, name='home'),

    # Accounts (login, register, profile, logout)
    path('', include('accounts.urls')),

    # Jobs app
    path('jobs/', include('jobs.urls', namespace='jobs')),
]

# Media files (resumes, profile images)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)