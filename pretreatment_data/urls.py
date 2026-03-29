from django.urls import re_path
from pretreatment_data import views

app_name = "pretreatment_data"

urlpatterns = [

# #     re_path(r'^PTOverview/$', views.live_data,name='PTOverview'),
    re_path(r'^zonespecdata/$', views.zone_spec_data,name='zonespecdata'),
# #     re_path(r'^spareraise/$', views.sparepartlist,name='spareraise'),
# #     re_path(r'^charttest/(?P<equip_slug>[\w\-]+)/$', views.get_data,name='charttest'),
# #     re_path(r'^(?P<equip_slug>[\w\-]+)/$', views.pus_111_data, name='pus_111'),
        re_path(r'^(?P<equip_slug>[\w\-]+)/analysis/$', views.pus_data, name='analysis'),
    	re_path(r'^eq/maint/(?P<equip_slug>[\w\-]+)/$', views.equip_maint,name='equip_maint'),
# #     re_path(r'^(?P<equip_slug>[\w\-]+)/maintenance/$', views.pus_data_maintenance, name='pus111_maintenance'),
# #





    #   re_path(r'^opc/$', views.myopc,name='opc'),
]
