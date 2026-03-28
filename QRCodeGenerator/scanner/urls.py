from django.urls import path
from . import views

app_name = 'scanner'

urlpatterns = [
    path('', views.scan, name='scan'),
    path('api/scan/', views.scan_api, name='scan_api'),
]
