from django.urls import re_path
from Dashboard import views

app_name = "Dashboard"
handler404 = views.handler404
handler500 = views.handler500
urlpatterns = [
    # re_path(r'^$', views.Welcome,name='welcome'),
    re_path(r'^$', views.Dashboard, name='index'),
    re_path(r'^configurations/$', views.initial_config, name='initial_config'),
    re_path(r'^vibflow/$', views.Vibflow, name='vibflow'),
    re_path(r'^add_project_name/$', views.add_project_name, name='add_project_name'),
    re_path(r'^add_facility_name/$', views.add_facility_name, name='add_facility_name'),
    re_path(r'^add_tags_name/$', views.add_tags_name, name='add_tags_name'),
    re_path(r'^add_equip_list/$', views.add_equip_list, name='add_equip_list'),
    re_path(r'^overview/$', views.Overview,name='overview'),
    re_path(r'^overview/(?P<project_name>\w+)/(?P<facility_name>\w+)/$', views.Overview, name='overview'),
    re_path(r'^overflow/$', views.Overflow, name='overflow'),
    re_path(r'^fast_chart/$', views.fast_chart, name='fast_chart'),
    re_path(r'^booth-data/$', views.booth_alldata, name='booth_alldata'),
    re_path(r'^oven-data/$', views.oven_alldata, name='oven_alldata'),
    re_path(r'^detail-temp/$', views.temp_alldata, name='temp_alldata'),
    re_path(r'^user_dash/$', views.user_dash, name='user_dash'),
    re_path(r'^user_dash_data/$', views.get_theme_data1, name='user_dash_data'),
    re_path(r'^demochart/$', views.chart_testing, name='demochart'),
    re_path(r'^edit/dashboard/$', views.EditDashboard, name='edit_dashboard'),



    # re_path(r'^OEE/$', views.OEEDashboard,name='OEE'),
    # re_path(r'^opc/$', views.myopc,name='opc'),
]



