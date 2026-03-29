from django.urls import re_path, include
from api import AlertViews
from rest_framework import routers


router = routers.DefaultRouter()
router.include_format_suffixes = False
router.register(r'alert_crud', AlertViews.ALertConfigViewSet)
# router.register(r'ml', AnalysisViews.TableAnalysisMlViewSet)/

app_name = "alertApi"

urlpatterns = [
    re_path(r'^(?P<tag_address>[\w\-]+)/$', AlertViews.AlertConfig.as_view()),
    re_path(r'^', include(router.urls))
]
