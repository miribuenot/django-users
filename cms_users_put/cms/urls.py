from django.urls import path

from . import views

urlpatterns = [
    path('favicon.ico', views.favicon),
    path('<str:llave>', views.manage_petition),

    path('', views.index),
]
