from django.urls import re_path
from quality import views



app_name = "quality"

urlpatterns = [

        re_path(r'^quality/$', views.quality, name='quality'),
        # re_path(r'^preinspect/$', views.preinspection, name='preinspect'),
        # re_path(r'^inspection1/$', views.inspection1, name='inspection1'),
        re_path(r'^partsreason/$', views.partsreason, name='partsreason'),
        re_path(r'^bodycheck/$', views.bodycheck, name='bodycheck'),
        re_path(r'^trace/$', views.trace, name='trace'),
        re_path(r'^model/$', views.Models, name='models'),
        re_path(r'^model/parts/$', views.modelPartUpdate, name='modelPartUpdate'),
        re_path(r'^inspection_new_data/$', views.inspection_new_data, name='inspection_new_data'),



]
