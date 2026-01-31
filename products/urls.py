from django.urls import path
from products import views

urlpatterns = [
    path('hello/', views.hello_world),
    path('hello/<slug:username>/', views.hello_neha),
]
