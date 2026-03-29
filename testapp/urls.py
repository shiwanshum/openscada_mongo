from django.urls import re_path, include
from testapp import views
from rest_framework import routers


router = routers.DefaultRouter()
router.include_format_suffixes = False
router.register(r'equipment', views.EquipmentListViewSet)

app_name = "testapp"
urlpatterns = [

    re_path(r'^remark/', include(router.urls)),

    re_path(r'^new/', views.new , name='new')
    ]



