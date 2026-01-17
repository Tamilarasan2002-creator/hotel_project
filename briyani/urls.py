from django.urls import path
from . import views

urlpatterns = [
    path('briyani/',views.briyani_page,name='briyani'),
]