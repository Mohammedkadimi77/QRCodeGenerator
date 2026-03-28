from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('history/', views.history, name='history'),
    path('generate/', views.generate_qr, name='generate_qr'),
]
