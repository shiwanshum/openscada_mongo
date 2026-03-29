from django.urls import re_path
from robots import views



app_name = "robot"

urlpatterns = [
    re_path(r'^(?P<booth_name>[\w\-]+)/(?P<robot_slug>[\w\-]+)/$', views.robot_data, name='robot'),
    # re_path(r'^lsr1/$', views.Robotlistview.as_view(), name='robot'),
    
    
]