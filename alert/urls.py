from django.urls import re_path
from alert import views
from api import alert_data 




app_name = "alert"

urlpatterns = [
    re_path(r'^alert/$', views.post, name='alert'),
    re_path(r'^(?P<tag_slug>[\w\-]+)/$', alert_data.AlertData.as_view(), name='alertdata'),

]