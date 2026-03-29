from django.shortcuts import render
from configuration.models import AlarmList, EquipmentList, EquipTagsList, ProjectName, FacilityName
from scada.serializers import AlarmListSerializer, EquipmentListSerializer, EquipTagsListSerializer, AlarmLogSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Q
import datetime
from datetime import timedelta
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
import pprint
from api.utils import RightSidePanelData
from data_logs.models import AlarmLog,EquipmentDataLog,UserAlarmLog
# from alarm.serializers import AlarmLogSerializer
from data_logs.serializers import AlarmsLogSerializer,EquipmentDataLogSerializer,UsersAlarmLogSerializer
from django.utils.decorators import method_decorator
from django.views.generic import View
from rest_framework import viewsets
from rest_framework.decorators import action
from scada.filters import AlarmLogFilter
from rest_framework import generics,filters
from django.http import HttpResponse, HttpResponseRedirect



   


class EquipmentDetail(APIView):
    """
    Get Trends
    # """
    

    def get(self, request, fac_name, slug, format=None):
        data = RightSidePanelData(slug)
        return Response(data)


class FacilityEquptments(APIView):
    "GET ALL FACILTY Equipmets"

    def get(self, request, fac_name, format=None):
        alarm_type = EquipTagsList.objects.filter(facility_name__facility__facility_name=fac_name)
        alarm_type_serializer = EquipTagsListSerializer(alarm_type, many=True)
        return Response(alarm_type_serializer.data)    

class AlarmsViewSet(viewsets.ModelViewSet):
    queryset = AlarmLog.objects.all().order_by('-starttime')
    serializer_class = AlarmsLogSerializer 
    
    @action(detail=False, methods=['get'])
    def get_current_alarm(self, request):
        now = datetime.datetime.now() - datetime.timedelta(days=50)
        queryset = AlarmLog.objects.filter(starttime__date__gte=now.date(), acknowledged="Pending", active=True).order_by('-starttime')
        # queryset = queryset.distinct('i_o')
        serializer_class = self.serializer_class(queryset, many=True)
        return Response(serializer_class.data)

    @action(detail=False, methods=['post'])
    def get_historical_alarm_filter(self, request):
        print(request.POST)
        if request.POST.get('facility') and request.POST.get('i_o')!='Select I/O Address' and request.POST.get('start_date'):
            queryset = AlarmLog.objects.filter(facility__facility_name=request.POST.get('facility'),i_o=request.POST.get('i_o'),starttime__date=request.POST.get('start_date')).order_by('-starttime')
        elif request.POST.get('facility') and request.POST.get('i_o')!='Select I/O Address':
            queryset = AlarmLog.objects.filter(facility__facility_name=request.POST.get('facility'),i_o=request.POST.get('i_o')).order_by('-starttime')
        elif request.POST.get('facility') and request.POST.get('start_date') and request.POST.get('i_o') =='Select I/O Address':
            queryset = AlarmLog.objects.filter(facility__facility_name=request.POST.get('facility'),starttime__date=request.POST.get('start_date')).order_by('-starttime')
        serializer_class = self.serializer_class(queryset, many=True)
        return Response(serializer_class.data)

    @action(detail=False, methods=['get'])
    def get_historical_alarm(self, request):
        queryset = AlarmLog.objects.filter(active=False).order_by('-starttime')
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.serializer_class(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer_class = self.serializer_class(queryset, many=True)
        return Response(serializer_class.data)

    @action(detail=False, methods=['post'])
    def get_acknowledge_current_alarm(self,request):
        if 'bulk' in request.POST:
            for alarm in AlarmLog.objects.filter(acknowledged="Pending"):
                log = UserAlarmLog()
                log.alarmlog = alarm
                log.user = request.user
                log.changed_zone=alarm.facility
                log.changed_priority=alarm.priority
                log.action =  request.POST.get('bulk_msg')
                log.save()
            alarms = AlarmLog.objects.filter(acknowledged="Pending").update(acknowledged = "Acknowledged",active=False,endtime=datetime.datetime.now())
            return HttpResponseRedirect('/scada/alarmlog/')

        else:
            alr_log = AlarmLog.objects.get(id=request.POST.get('ids'))            
            log = UserAlarmLog()
            log.alarmlog = alr_log
            log.user = request.user
            log.changed_zone=request.POST.get('zone')
            log.changed_priority=request.POST.get('priority')
            log.action =  request.POST.get('reason')
            log.save()
            alr_log.zone=request.POST.get('zone')
            alr_log.priority=request.POST.get('priority')
            alr_log.acknowledged = "Acknowledged"
            alr_log.endtime=datetime.datetime.now()
            alr_log.active=False
            alr_log.save()
            return HttpResponseRedirect('/scada/alarmlog/')

