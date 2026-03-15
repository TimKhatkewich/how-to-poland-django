from django.urls import path
from . import views

urlpatterns = [
    path('', views.initiative_list, name='initiative_list'),
    path('add/', views.initiative_add, name='initiative_add'),
    path('initiative/<int:pk>/', views.initiative_detail, name='initiative_detail'),
]