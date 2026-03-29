from django.urls import re_path, include
from api import InspectionView
urlpatterns = [
    re_path(r'^inspect_new_model/$', InspectionView.BodyDataAPI.as_view()),
]
