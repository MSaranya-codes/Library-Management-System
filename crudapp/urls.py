from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_book, name='list'),
    path('create/', views.create_book, name='create'),
    path('update/<int:id>/', views.update_book, name='update'),
    path('delete/<int:id>/', views.delete_book, name='delete'),
]
