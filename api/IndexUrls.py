from django.urls import re_path, include
from api import IndexViews
urlpatterns = [
    re_path(r'^charts/(?P<pk>[0-9]+)/$', IndexViews.GraphData.as_view()),
    re_path(r'^realtimedata/(?P<pk>[0-9]+)/$', IndexViews.RealTimeData.as_view()),
    re_path(r'^faultalarms/$', IndexViews.faultAlarms.as_view()),
]
