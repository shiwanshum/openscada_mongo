from django.urls import re_path, include
from api import AnalysisViews
from rest_framework import routers


router = routers.DefaultRouter()
router.include_format_suffixes = False
router.register(r'datalogs', AnalysisViews.EquipmentDataLogViewSet)
# Use a distinct basename to avoid clashing with the EquipmentDataLogViewSet
# default that would otherwise resolve to "equipmentdatalog".
router.register(r'ml', AnalysisViews.TableAnalysisMlViewSet, basename='equipmentdatalog-ml')

app_name = "Analysis"
urlpatterns = [
    # re_path(r'^project/$', project_list, name = "project_list"),
    re_path(r'^', include(router.urls))
   
]
