from django.urls import include, re_path
from api.ExportReportView import ReportsAPI
from api import ExportReportView
from rest_framework import routers


router = routers.DefaultRouter()
router.include_format_suffixes = False
router.register(r'export', ReportsAPI, basename='exportreport')
router.register(r'export_data', ExportReportView.ExportDataLogViewSet)

# router = DefaultRouter()
# router.register('', , base_name='Report')

urlpatterns = [
    re_path('^', include(router.urls)),
]
