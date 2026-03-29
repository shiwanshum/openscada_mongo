from django.urls import re_path, include
from api import TrendsViews
urlpatterns = [
    re_path(r'^(?P<fac_name>[\w\-]+)/$', TrendsViews.TrendData.as_view()),

]
