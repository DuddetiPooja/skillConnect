from django.contrib import admin
from django.urls import path, include
from accounts.views import home
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Accounts (login, register, profile)
    path('', include('accounts.urls')),

    # Jobs app
    path('jobs/', include('jobs.urls', namespace='jobs')),

    # Home
    path('', home, name='home'),
]

# Media files (profile images, etc.)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
