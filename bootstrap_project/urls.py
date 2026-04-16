#Include the app's URLs in the project’s urls.py: 
from django.contrib import admin 
from django.urls import path, include 
urlpatterns = [ 
    path('admin/', admin.site.urls), 
    path('', include('demo.urls')),  # Include demo app URLs 
]