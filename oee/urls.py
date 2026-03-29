from django.urls import re_path
from oee import views

app_name = "oee"
urlpatterns = [
    re_path(r'^report/', views.PlantReport, name='oee'),
]
