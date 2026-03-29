from django.urls import re_path
from TagDatabase import views


app_name = "TagDatabase"

urlpatterns = [

        re_path(r'^taginsert/$', views.InserTags,name='taginsert'),


]
