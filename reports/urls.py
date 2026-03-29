from django.urls import re_path, include
from reports import views
from .views import GetEquipLog

from rest_framework import routers
# router = routers.DefaultRouter()
# router.register(r'datalog', views.GetEquipLog)


app_name = "reports"
urlpatterns = [

    re_path(r'^plantreport/$', views.PlantReport,name='plantreport'),
    re_path(r'^scada/(?P<slug>[\w\-]+)/analysis/$', views.Equipanalysis, name='Equipanalysis'),
    re_path(r'^analysis/analog/$', views.PlantFloatTagAnalysis, name='Plantanalysis'),
    re_path(r'^analysis/digital/$', views.PlantBoolTagAnalysis, name='Plantdigitalanalysis'),
    re_path(r'^table_template/$', views.table , name='table_template'),
    re_path(r'^new_data/(?P<pk>[\w\-]+)/$',GetEquipLog.as_view({'get': 'list',}) , name='new_data'),
    re_path(r'^graph/(?P<pk>[\w\-]+)/$',GetEquipLog.as_view({'get': 'get',}) , name='graph'),

    # re_path(r'^data/', include(router.urls)),
]
