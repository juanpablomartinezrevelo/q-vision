from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('ruta-net/', views.ruta_net, name='ruta_net'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]