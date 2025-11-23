from django.urls import path
from . import views

urlpatterns = [
    path('', views.car_list, name='car_list'),
    path('add/', views.car_create, name='car_add'),
    path('<int:pk>/edit/', views.car_update, name='car_edit'),
    path('<int:pk>/delete/', views.car_delete, name='car_delete'),
]
