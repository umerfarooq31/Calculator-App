# Calculator/urls.py (Project level)

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Ensure this is 'cal_app.urls'
    path('', include('cal_app.urls')),
]