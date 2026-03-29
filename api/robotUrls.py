from django.urls import re_path
from api import robotViews

urlpatterns = [
    re_path(r'^(?P<id>(\d+))/$', robotViews.Robot_Data.as_view()),
    # re_path(r'^(?P<slug>[\w\-]+)/data/$', GTViews.GTPlantEquipmentsData.as_view()),
]
