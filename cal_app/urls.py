# cal_app/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # Path for rendering the main calculator interface
    path('', views.index, name='calculator_index'),
    # New path for handling the AJAX calculation requests
    path('calculate/', views.calculate_api, name='calculate_api'),
]