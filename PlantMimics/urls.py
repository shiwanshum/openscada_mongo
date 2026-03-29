from django.urls import re_path
from PlantMimics import views

app_name = "PlantMimics"

urlpatterns = [
    re_path(r'^Overview/$', views.PlantOverview,name='Overview'),
    re_path(r'^OvenOverview/$', views.OvenOverview,name='OvenOverview'),
    re_path(r'^ASUOverview/$', views.ASUOverview,name='ASUOverview'),
    re_path(r'^PTZone1/$', views.PTZone1,name='PTZone1'),
    re_path(r'^BoothOverview/$', views.BOOTHOverview,name='BOOTHOverview'),
    re_path(r'^assets_management/$', views.AssetManagement,name='assets_management'),
    
]
