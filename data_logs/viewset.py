import django_filters
from django_filters.rest_framework import DjangoFilterBackend
from data_logs.models import *
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .serializers import *


class ExportReportLogsViewSet(viewsets.ModelViewSet):
    queryset = ExportReportLogs.objects.all().order_by('id')
    serializer_class = ExportReportLogsSerializer



    