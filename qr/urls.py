from django.urls import re_path
from qr import views


app_name = "qr"
urlpatterns = [
    re_path(r'^qr_code', views.qr_code, name='qr_code'),
    re_path(r'^maint/$',views.maint, name='maint'),
    re_path(r'^maint/myactivity/$',views.myactivity, name='myactivity'),
    re_path(r'alert_equip_tags/(?P<fac_name>[\w\-]+)/$', views.get_alert_equip_tags, name='get_alert_equip_tags'),
    re_path(r'^(?P<fac_name>[\w\-]+)/(?P<slug>[\w\-]+)/$', views.equip_data,name='equip_data'),
    # re_path(r'^maint/(?P<fac_name>[\w\-]+)/$', views.equip_maint,name='equip_maint'),
   	re_path(r'^maint/get_eq/(?P<fac_name>[\w\-]+)/$', views.get_equip, name='get_equip'),
   	re_path(r'^maint/get_eq_tags/(?P<fac_name>[\w\-]+)/$', views.get_equip_tags, name='get_equip_tags'),
   	re_path(r'^maint/get_alarm_tags/(?P<fac_name>[\w\-]+)/$', views.get_alarm_tags, name='get_alarm_tags'),


]


