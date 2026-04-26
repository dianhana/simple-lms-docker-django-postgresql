from django.contrib import admin
from django.urls import path, include
from .api import api

urlpatterns = [
    path('admin/', admin.site.urls),

    # API (WAJIB ADA)
    path('api/', api.urls),

    # app kamu
    path('courses/', include('courses.urls')),

    # silk (optional)
    path('silk/', include('silk.urls', namespace='silk')),
]