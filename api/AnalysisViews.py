from data_logs.models import EquipmentDataLog
from data_logs.serializers import EquipmentDataLogSerializer
from django.core.exceptions import ObjectDoesNotExist
import datetime
from rest_framework import status
from rest_framework.response import Response
from django.http import Http404
from datetime import timedelta
from django.utils.decorators import method_decorator
from django.views.generic import View 
from rest_framework import viewsets
from rest_framework.decorators import action, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from api.filter import TableFilter, EquipmentDataLogFilter



class EquipmentDataLogViewSet(viewsets.ModelViewSet):
    queryset = EquipmentDataLog.objects.all().order_by('-id')
    serializer_class = EquipmentDataLogSerializer
    
    
    
    @action(detail=False, methods=['post'])
    def get_EquipmentDataLogViewSet(self, request):
        from_date = datetime.datetime.strptime(request.data.get('from_date'), '%Y-%m-%d')
        to_date =   datetime.datetime.strptime(request.data.get('to_date'),  '%Y-%m-%d')
        data = EquipmentDataLogFilter({'logged_at_after': from_date.date(), "logged_at_before":to_date.date()})
        queryset = data.qs.order_by('-logged_at')
        serializer_class = self.serializer_class(queryset, many=True)
        return Response(serializer_class.data)



# class EquipmentDataLogViewSet(viewsets.ModelViewSet):
#     queryset = EquipmentDataLog.objects.all().order_by("-id")
#     serializer_class = EquipmentDataLogSerializer
    
#     @action(detail=True, methods=['get'])
#     def get_logs(self, request, pk):
#         print("analysis")
#         # try:
            
#         # except ObjectDoesNotExist:
#         #     raise Http404
#         try:
#             queryset = EquipmentDataLog.objects.filter(equip_id= pk).order_by("-id")
#             page = self.paginate_queryset(queryset)
#             serializer = self.get_serializer(queryset, many=True)
#             return Response(serializer.data)
#         except ObjectDoesNotExist:
#             return Response(serializer.errors,
#                             status=status.HTTP_400_BAD_REQUEST)
            





class TableAnalysisMlViewSet(viewsets.ModelViewSet):
    queryset = EquipmentDataLog.objects.all().order_by('-id')
    serializer_class = EquipmentDataLogSerializer
    
   
    
    @action(detail=False, methods=['get'])
    def get_DateRangeDataTableML(self, request):
        from_date = datetime.datetime.now()
  
        data = TableFilter({"logged_at_before":from_date.date()})
        print(data)
       # to_date =   datetime.datetime.strptime(request.data.get('to_date'),  '%Y-%m-%d')
        # data = EquipmentDataLog.objects.filter(equip_id= 435)
        queryset = data.qs.order_by('-id')
        print(queryset)
        serializer_class = self.serializer_class(queryset, many=True)
        return Response(serializer_class.data)  