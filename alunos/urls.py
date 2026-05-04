from django.urls import path, include
from django.shortcuts import render
from . import views

app_name = 'alunos'

urlpatterns = [
    path('lista/', views.lista, name='lista'),
    path('novo/', views.novo, name='novo'),
    path('detalhe/', views.detalhe, name='detalhe'),
]
