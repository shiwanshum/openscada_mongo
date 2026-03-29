from django.urls import re_path
from configuration import views
from api import ConfigurationViews

app_name = "configuration"

urlpatterns = [ 
        re_path(r'^configuration/$', views.Configuration.as_view(), name='ConfigProjectName'),
        # re_path(r'^configuration/step_1/facility_name/$', views.Configuration.as_view(), name='ConfigFacilityName'),
        # re_path(r'^configuration/$', views.Config, name='config'),
        re_path(r'^userconfiguration/$', views.userlevelconfig, name='userlevelconfig'),
        re_path(r'^bulkupload/$', views.BulkUpdate, name='upload'),
        # re_path(r'^configuration/upload/csv/$', views.UploadFile, name='fileupload'),
        re_path(r'^alerts/$', views.Alertconfig, name='Alertconfiguration'),
        re_path(r'^tssconfig/$', views.Tssconfig, name='tssconfiguration'),
        re_path(r'^config-facility/$', views.Addfacility, name='Plant_Facility'),
        re_path(r'^EquipTagSP/$', views.EquipTagSP, name='EquipTagSP'),

]
