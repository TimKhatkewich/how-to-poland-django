from django.urls import path
from . import views

urlpatterns = [
    path('', views.main_page, name='main_page'),
    path('initiatives/', views.initiative_list, name='initiative_list'),
    path('add/', views.initiative_add, name='initiative_add'),
    path('initiative/<int:pk>/', views.initiative_detail, name='initiative_detail'),
    path('initiative/<int:pk>/like/', views.like_initiative, name='like_initiative'),
    path('initiative/<int:pk>/favorite/', views.add_to_favorites, name='add_to_favorites'),
    path('favorites/', views.favorites_list, name='favorites_list'),
]