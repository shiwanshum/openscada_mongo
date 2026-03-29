from django.urls import re_path
from api import mttf_mtbrviews

urlpatterns = [
    re_path(r'^calculation/$', mttf_mtbrviews.Mttrcalculation.as_view()),
    re_path(r'^init/$', mttf_mtbrviews.MttrcalculationInit.as_view()),
]
