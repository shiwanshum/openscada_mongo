from django.urls import re_path, include
from api import UserProfileViews
urlpatterns = [
    re_path(r'^(?P<level>[\w\-]+)/$', UserProfileViews.UserProfileLevelData.as_view()),
    re_path(r'^profile/(?P<pk>[0-9]+)/$', UserProfileViews.UserProfileCrud.as_view()),    

]