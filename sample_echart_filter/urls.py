from django.urls import re_path
from sample_echart_filter import views
from .filters import Pus111Filter
from django_filters.views import FilterView
# from sample_echart_filter.views import pozyx_data

app_name = "sample_echart_filter"

urlpatterns = [

        re_path(r'^echartSample/$', views.echartSample,name='echartSample'),
        re_path(r'^search/$', FilterView.as_view(filterset_class=Pus111Filter,
        template_name='sample_echart/filter.html'), name='search'),
        re_path(r'^equip/$', views.get_data,name='equip'),
        re_path(r'^zone/$', views.zonecheck,name='zone'),
        re_path(r'^pozyx/$', views.pozyx,name='pozyx'),
        re_path(r'^pozyx_dat/$', views.pozyx_data,name='pozyx_dat'),
        re_path(r'^test_dat/$', views.test_data,name='test_dat'),
        re_path(r'^graco-trigger/$', views.graco,name='graco-trigger'),







]
