from django.urls import re_path, include
from api import ScadaView
from rest_framework import routers

router = routers.DefaultRouter()
router.include_format_suffixes = False
router.register(r'alarmlog', ScadaView.AlarmsViewSet)


app_name = "scada"
urlpatterns = [
    re_path('^', include(router.urls)),
    # re_path(r'^alarmlog/$', alarmlog_list, name = "alarmlog_list"),
    re_path(r'^(?P<fac_name>[\w\-]+)/(?P<slug>[\w\-]+)/$', ScadaView.EquipmentDetail.as_view()),
    re_path(r'^(?P<fac_name>[\w\-]+)/alarm_types/$', ScadaView.FacilityEquptments.as_view()),

]
