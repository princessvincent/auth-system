from django.urls import path

from rest_framework import routers

from user import views

urlpatterns = [
    path('register', views.RegisterView.as_view(), name='register'),
    path('login', views.LoginView.as_view(), name='login'),
    path('refresh/token', views.RefreshTokenView.as_view(), name='refresh'),
]
