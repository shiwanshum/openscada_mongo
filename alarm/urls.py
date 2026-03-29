from django.urls import re_path
from alarm import views
from django_filters.views import FilterView


app_name = "alarm"

urlpatterns = [

        re_path(r'^openscada-configuration/$', views.InsertAlarms, name='alarminsert'),
        re_path(r'^currentalarms/$', views.alarmLog, name='currentalarms'),
        re_path(r'^alarmshistory/$', views.HistoricAlarm, name='alarmhistory'),
        re_path(r'^useralarmlog/$', views.PriorityCharts, name='useralrnlog'),
        # re_path(r'^logs/$', views.GetAlarmLog, name='GetAlarmLog'),
        re_path(r'^kep/$', views.kep, name='kep'),
        re_path(r'^mtbf/$', views.MtbfVsMttr, name='MtbfVsMttr'),
            # re_path(r'^alarminsert/$', FilterView.as_view(filterset_class=InsertAlarms,
            # template_name='Alarm/filter.html'), name='alarminsert'),


]
