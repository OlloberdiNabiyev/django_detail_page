from django.urls import path
from .views import *

urlpatterns = [
    path('',ret_cars,name='home'),
    path('cars/<int:id>/',car_detail, name='car_detail'),
    path('about/',about, name='about')
]