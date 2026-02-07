from django.urls import path
from . import views

urlpatterns = [
    path('',views.converter, name='converter'),
    path('converter/',views.converter, name='converter'),
]
