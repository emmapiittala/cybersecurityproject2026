from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name = 'cleaning'
urlpatterns = [
    path('', views.index, name='index'),
    path('<int:cleaning_id>/', views.detail, name='detail'),
    path('add/', views.add, name='add'),
    path('<int:cleaning_id>/delete', views.delete, name='delete'),
    
]