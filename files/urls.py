from django.urls import path
from . import views

urlpatterns = [
    path('', views.file_list, name='file_list'),
    path('delete/<int:pk>/', views.file_delete, name='file_delete'),
]
