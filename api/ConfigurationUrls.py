from django.urls import re_path, include
from api import ConfigurationViews
from rest_framework import routers


router = routers.DefaultRouter()
router.include_format_suffixes = False
router.register(r'projects', ConfigurationViews.ProjectListViewSet)
router.register(r'equipment', ConfigurationViews.EquipmentListViewSet)
router.register(r'equipmenttag', ConfigurationViews.EquipmentTagListViewSet)
router.register(r'alarmlist', ConfigurationViews.AlarmListViewSet)
router.register(r'facilities',ConfigurationViews.FacilityListViewSet)
router.register(r'modules',ConfigurationViews.ItipsModulesViewSet)

app_name = "configuration"
urlpatterns = [
    re_path(r'^updatesp/$', ConfigurationViews.UpdateSP.as_view(), name='updatesp'),

    # re_path(r'^project/$', project_list, name = "project_list"),
    re_path(r'^', include(router.urls))
   
]
