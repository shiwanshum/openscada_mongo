from django.core.exceptions import ObjectDoesNotExist
import datetime, timeit
import requests
from rest_framework import status
from rest_framework.response import Response
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from datetime import timedelta
from django.utils.decorators import method_decorator
from django.views.generic import View
from rest_framework import viewsets
from rest_framework.decorators import action, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.views import APIView
from data_logs.models import EquipmentDataLog

class Mttrcalculation(APIView):
    def post(self,request,format=None):
        data = {}
        data['dates'] = []
        data['mttr_aaray'] = []
        data['mtbf_aaray'] = []
        day_delta = datetime.timedelta(days=1)
        start_date = datetime.datetime.strptime(request.POST.get('startDate'), "%Y-%m-%d %H:%M:%S")
        end_date = datetime.datetime.strptime(request.POST.get('endDate'), "%Y-%m-%d %H:%M:%S")
        equips=['PUMP','FAN', 'MOTOR']
        for i in range((end_date - start_date).days):
            filter_date = (start_date + i*day_delta).date()
            data['dates'].append(filter_date.strftime("%Y-%m-%d"))
            data['total_failure_hrs_datewise'] = 0
            data['total_uptime_hrs_datewise'] = 0
            query =EquipmentDataLog.objects.filter(project_name__project_name=request.POST.get('project'), 
                                                   facility__facility_name=request.POST.get('facility'),
                                                   equip_id__equip_id=request.POST.get('equip_name'),
                                                   tag_address__status_type="FAULT", value=True, 
                                                   logged_at_date__date=filter_date,
                                                   equip_id__equip_type__in = equips).order_by("-id"),
                                                   

            num_of_failiures = query.count()
            if num_of_failiures > 0:
                
                for i, duration_failure in enumerate(query):
                    if i < len(query)-1:
                        diff = query[i].logged_at_date.timestamp() - query[i+1].logged_at_date.timestamp()
                        data['total_failure_hrs_datewise'] = data['total_failure_hrs_datewise'] + diff
                data['total_failure_hrs_datewise'] = round(data['total_failure_hrs_datewise']/3600, 2)
                data['mttr_datewise'] = round(round(data['total_failure_hrs_datewise'], 2)/num_of_failiures, 5)
                data['mttr_aaray'].append(data['mttr_datewise'])
            else:
                data['mttr_datewise'] = 0.0
                data['mttr_aaray'].append(0.0000)
            
            query_uptime = EquipmentDataLog.objects.filter(project_name__project_name=request.POST.get('project'), 
                                                          facility__facility_name=request.POST.get('facility'),  
                                                          tag_address__status_type="FAULT", value=False,
                                                          equip_id__equip_id=request.POST.get('equip_name'),
                                                          logged_at_date__date=filter_date
                                                          ).order_by("-id")
   
            if query_uptime.count() > 0 and num_of_failiures > 0:
                
                for i, duration_failure in enumerate(query_uptime):
                    if i < len(query_uptime)-1:
                        diff = query_uptime[i].logged_at_date.timestamp() - query_uptime[i+1].logged_at_date.timestamp()
                        data['total_uptime_hrs_datewise'] = data['total_uptime_hrs_datewise'] + diff
                data['total_uptime_hrs_datewise'] = round(data['total_uptime_hrs_datewise']/3600, 2)
                data['mtbf_datewise'] = round(round(data['total_uptime_hrs_datewise'], 2)/num_of_failiures, 5)
                data['mtbf_aaray'].append(data['mttr_datewise'])
            else:
                data['mtbf_datewise'] = 00
                data['mtbf_aaray'].append(0.00000)
        data['num_of_failiures']=num_of_failiures
        data['sum']= data['total_uptime_hrs_datewise'] + data['total_failure_hrs_datewise']
                    
        # startdatetime = datetime.datetime.strptime(request.POST.get('startDate'), "%Y-%m-%d %H:%M:%S")
        # enddatetime = datetime.datetime.strptime(request.POST.get('endDate'), "%Y-%m-%d %H:%M:%S")
        # failure_occured = EquipmentDataLog.objects.filter(tag_address__status_type="FAULT", value=True, 
        #                                                   project_name__project_name=request.POST.get('project_name'), 
        #                                                   facility__facility_name=request.POST.get('fac_name'), 
        #                                                   equip_id__equip_id=request.POST.get('equip_name'),
        #                                                   logged_at_date__gte = startdatetime, 
        #                                                   logged_at_date__lte= enddatetime
        #                                                   ).order_by("-id")


        
        # # failure_occured = EquipmentDataLog.objects.filter(tag_address__status_type="FAULT", value=True).order_by("-id")
        # total_failure_hrs = 0
        # if failure_occured:
        #     for i, duration_failure in enumerate(failure_occured):
        #         if duration_failure.logged_at_date in data['dates']:
        #             data['dates'].append(duration_failure.logged_at_date)
        #         if i < len(failure_occured)-1:
        #             diff = failure_occured[i].logged_at_date.timestamp() - failure_occured[i+1].logged_at_date.timestamp()
        #             data['total_failure_hrs'] = total_failure_hrs + diff
        #     data['total_failure_hrs'] = round(total_failure_hrs/3600, 2)
        # num_of_failiures = failure_occured.count()        
        # if  num_of_failiures>0:

        #     if total_failure_hrs > 0:
        #         mttr = round(round(total_failure_hrs, 2)/num_of_failiures, 2)

        #     running_occured = EquipmentDataLog.objects.filter(tag_address__status_type="FAULT", value=True, 
        #                                                     project_name__project_name=request.POST.get('project_name'), 
        #                                                     facility__facility_name=request.POST.get('fac_name'), 
        #                                                     equip_id__equip_id=request.POST.get('equip_name'),
        #                                                     logged_at_date__gte = startdatetime, 
        #                                                     logged_at_date__lte= enddatetime
        #                                                   ).order_by("-id")
        #     total_running_hrs = 0
        #     if running_occured:
        #         for i, duration_failure in enumerate(running_occured):
        #             if i < len(running_occured)-1:
        #                 diff = running_occured[i].logged_at_date.timestamp() - running_occured[i+1].logged_at_date.timestamp()
        #                 total_running_hrs = total_running_hrs + diff
        #     data['total_running_hrs'] = round(total_running_hrs/3600, 2)

        #     data['mmtr_datewise'] =  round(round(total_running_hrs, 2)/num_of_failiures, 2)

        #     data['mttr_aaray'].append(data['mttr_datewise']) 

        #     data = {
        #         'total_failure_hrs': total_failure_hrs,
        #         'total_runing_hrs':total_running_hrs,
        #         'num_of_failures': num_of_failiures,
        #         'sum':int(total_failure_hrs)+int(total_running_hrs),
        #         'mttr': mttr,
        #         'mtbf': mtbf 
        #     }
        # else:    

        #      data = {
        #         'total_failure_hrs': 0,
        #         'total_runing_hrs':0,
        #         'num_of_failures': 0,
        #         'sum':0,
        #         'mttr': 0,
        #         'mtbf': 0,
        #     }

        return Response(data)   

# class faultEquipments

class MttrcalculationInit(APIView):
    def get(self,request,format=None):
        # print('bbbbbbbbbbbbbbbb')
        data = {}
        now = datetime.datetime.now()
        end_date_init = now - datetime.timedelta(days=3)
        data['dates'] = []
        data['mttr_aaray'] = []
        data['mtbf_aaray'] = []
        day_delta = datetime.timedelta(days=1)
        timestamp = datetime.datetime.now().strftime('%y-%m-%d_%H:%M:%S')
        datestamp = datetime.datetime.now()
        start_time = timeit.default_timer()
        equips=['PUMP','FAN', 'MOTOR']
        for i in range((now - end_date_init).days):
            filter_date = (now - i*day_delta).date()
            data['dates'].append(filter_date.strftime("%Y-%m-%d"))
            data['total_failure_hrs_datewise'] = 0
            data['total_uptime_hrs_datewise'] = 0
            query =EquipmentDataLog.objects.filter(tag_address__status_type="FAULT", value=True, equip_id__equip_type__in = equips).order_by("-id")
            num_of_failiures = query.count()
            if num_of_failiures > 0:
                for i, duration_failure in enumerate(query):
                    if i < len(query)-1:
                        diff = query[i].logged_at_date.timestamp() - query[i+1].logged_at_date.timestamp()
                        data['total_failure_hrs_datewise'] = data['total_failure_hrs_datewise'] + diff
                data['total_failure_hrs_datewise'] = round(data['total_failure_hrs_datewise']/3600, 2)
                data['mttr_datewise'] = round(round(data['total_failure_hrs_datewise'], 2)/num_of_failiures, 5)
                data['mttr_aaray'].append(data['mttr_datewise'])
            else:
                data['mttr_aaray'].append(0.00000)
            query_uptime = EquipmentDataLog.objects.filter(tag_address__status_type="FAULT", value=False, equip_id__equip_type__in = equips).order_by("-id")
            if query_uptime.count() > 0 and num_of_failiures > 0:
                for i, duration_failure in enumerate(query_uptime):
                    if i < len(query_uptime)-1:
                        diff = query_uptime[i].logged_at_date.timestamp() - query_uptime[i+1].logged_at_date.timestamp()
                        data['total_uptime_hrs_datewise'] = data['total_uptime_hrs_datewise'] + diff
                data['total_uptime_hrs_datewise'] = round(data['total_uptime_hrs_datewise']/3600, 2)
                data['mtbf_datewise'] = round(round(data['total_uptime_hrs_datewise'], 2)/num_of_failiures, 5)
                data['mtbf_aaray'].append(data['mttr_datewise'])
            else:
                data['mtbf_aaray'].append(0.00000)
            data['num_of_failiures']=num_of_failiures
            data['sum']= data['total_uptime_hrs_datewise'] + data['total_failure_hrs_datewise']
            # print(data)
        print("Time taken out for a MttrcalculationInit loop",timeit.default_timer() - start_time)
        return Response(data)
    



        