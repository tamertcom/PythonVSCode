from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.index, name="index"),     #atilsamancioglu.com/databaseapp/ -> views.index
]