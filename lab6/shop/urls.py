from django.urls import path
from . import views

urlpatterns = [
    path("", views.index),
    path("api/products/", views.products_api),
]
