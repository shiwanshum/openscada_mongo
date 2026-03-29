from django.urls import re_path, include
from api import views


app_name = "api"

urlpatterns = [
    re_path(r'^inspection/', include('api.InspectionUrls')),
    re_path(r'^i_o/', include('api.IndexUrls')),
    re_path(r'^analysis/', include('api.AnalysisUrls')),
    re_path(r'^data_logs/$', views.ScriptData.as_view()),
    # re_path(r'^robot/', include('api.robotUrls')),
    re_path(r'^chat/', include('api.chatUrls')),
    re_path(r'^scada/', include('api.ScadaUrls')),
    re_path(r'^configuration/', include('api.ConfigurationUrls')),
    # re_path(r'^control/', include('api.RightControlPanelUrls')),
    re_path(r'^reports/', include('api.ExportReportUrls')),
    re_path(r'^alert/', include('api.AlertUrls')),
    re_path(r'^user/', include('api.UserProfileUrls')),
    re_path(r'^mttr_mtbf/', include('api.mttrUrls')),
    re_path(r'^random/$', views.GenerateRandomData.as_view()),
    re_path(r'^add-model/$', views.ModelsAPi.as_view()),
    re_path(r'^model/parts/(?P<pk>[0-9]+)/$', views.ModelPart.as_view()),
    re_path(r'^model/parts/reason/(?P<pk>[0-9]+)/$', views.ModelPartReasonData.as_view()),
    # re_path(r'^(?P<equip_slug>[\w\-]+)/$', views.PlantEquipmentsHistory.as_view()),    
]


