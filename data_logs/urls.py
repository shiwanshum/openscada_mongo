from django.urls import re_path, include
from data_logs import views
from rest_framework import routers
from data_logs.viewset import ExportReportLogsViewSet
from data_logs import viewset


app_name = "data_logs"
router = routers.DefaultRouter()
router.include_format_suffixes = False
router.register(r'exports', viewset.ExportReportLogsViewSet)

urlpatterns = [
    re_path(r'^api/', include(router.urls)),
    re_path(r'^alarmlogs/$', views.AlarmLogs, name='alarmlogs'),
    re_path(r'^historicalarm/$', views.HistoricAlarm, name='historicalarm'),
    re_path(r'^alarmdata/$', views.AlarmData, name='alarmdata'),
    re_path(r'^logs/$',views.script_log_data, name='log_script'),
    re_path(r'^ip_log/$',views.ip_data, name='ip_log'),
    re_path(r'^export/$',views.export_data, name='export_script'),
    re_path(r'^export/(?P<exportreport>\w+)$',views.log_data, name='export_report'),
    re_path(r'^logs/equip_log/$',views.equip_log, name='equip_log'),
    re_path(r'^logs/get_equip_list/$', views.get_equip_list,name='get_equip_list'),
    re_path(r'^logs/get_equip_list_bool/$', views.get_equip_list_bool,name='get_equip_list_bool'),
    re_path(r'^logs/get_alarm_list/$', views.get_alarm_list,name='get_alarm_list'),
]
