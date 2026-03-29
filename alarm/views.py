from django.shortcuts import render
from .forms import AlarmInsert
from .models import alarmlist,  UserAlarmLogs, RepairTime
from data_logs.models import AlarmLog
from django.core import serializers
import json, datetime
from alarm.filters import AlarmListFilter
from django.core.exceptions import ObjectDoesNotExist
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.db.models import Count
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Q
from alarm.serializers import AlarmLogSerializer
import requests
from data_logs.models import EquipmentDataLog
from configuration.models import ProjectName
# Create your views here.from django.contrib.auth.decorators import login_required
@login_required(login_url='/login/')
def InsertAlarms(request):
    alarmhtml = AlarmInsert()
    fields = alarmlist.objects.all().order_by('id')
    alarm_filter = AlarmListFilter(request.GET, queryset= fields)
    if request.method == "POST":
        type_name = request.POST.get('TYPE' or None)
        zone_name = request.POST.get('ZONE' or None)
        io_name = request.POST.get('I_O_ADDRESS' or None)
        al_name = request.POST.get('NAME' or None)
        priority_name = request.POST.get('PRIORITY' or None)
        try:
            check = alarmlist.objects.get(i_o=io_name)
            return render(request, "Configuration/tssconfig.html")
        except ObjectDoesNotExist:
            EnterData = alarmlist(type=type_name , zone=zone_name , i_o = io_name, name=al_name, priority=priority_name)
            EnterData.save()
            return HttpResponseRedirect('/alarminsert/')
    context={
        "alarmhtml": alarmhtml,
        "fields": fields,
        "filter" : alarm_filter,
    }
    return render(request, "Configuration/tssconfig.html", context)

@login_required(login_url='/login/')
def alarmLog(request):
    context ={}
    if request.method == "POST":
        if 'bulk' in request.POST:
            print(request.POST.get('bulk_msg'))
            for alarm in alarmlog.objects.filter(acknowledged="Pending"):
                print("hiiii")
                log = UserAlarmLogs()
                log.alarmlog = alarm
                log.user = request.user
                log.action =  request.POST.get('bulk_msg')
                log.save()
            alarms = alarmlog.objects.filter(acknowledged="Pending").update(acknowledged = "Acknowledged")
            return HttpResponseRedirect('/currentalarms/')
        else:
            alr_log = alarmlog.objects.get(id=request.POST.get('ids'))
            log = UserAlarmLogs()
            log.alarmlog = alr_log
            log.user = request.user
            log.action =  request.POST.get('reason')
            log.save()
            alr_log.acknowledged = "Acknowledged"
            alr_log.save()

        return HttpResponseRedirect('/currentalarms/')
    return render(request, "Alarms/alarmlog.html" , context)

@login_required(login_url='/login/')
@csrf_exempt
def PriorityCharts(request , *args, **kwargs):
    # filter = AlarmListFilter()
    context = {}
    # now = datetime.datetime.now()
    # yesterday = datetime.datetime.now()-datetime.timedelta(days=1)
    # last_week = datetime.datetime.now()-datetime.timedelta(days=7)
    # last_month = datetime.datetime.now()-datetime.timedelta(days=30)
    # # print (last_month)
    context['process_today'] = alarmlog.objects.filter(priority__in=('P1', 'P2','P3', 'P4')).values('priority').annotate(Count('priority'))
    print(context['process_today'])
    # context['process_yesterday'] = alarmlog.objects.filter(priority__in=('P1', 'P2','P3', 'P4'), starttime__date=yesterday.date()).values('priority').annotate(Count('priority'))
    # context['process_last_week'] = alarmlog.objects.filter(priority__in=('P1', 'P2','P3', 'P4'), starttime__day__gte=last_week.day, starttime__month__gte=last_week.month, starttime__year__gte=last_week.year,).values('priority').annotate(Count('priority'))
    # context['process_last_month'] = alarmlog.objects.filter(priority__in=('P1', 'P2','P3', 'P4'), starttime__month__gte=last_month.month,  starttime__year__gte=last_month.year).values('priority').annotate(Count('priority'))
    # print(context['process_last_month'])
    context['p_alarms_table'] = alarmlog.objects.filter(priority__in=('P1','P2','P3','P4'))
    # if request.method == "GET":
    context['filter'] = AlarmListFilter(request.GET, queryset=alarmlog.objects.all())
    return render(request, "Alarms/charts-new.html", context)

# @login_required(login_url='/login/')
# @csrf_exempt
# def GetAlarmLog(request):
#     context = {}
#     now = datetime.datetime.now() - datetime.timedelta(days=50)
#     alarmlo = AlarmLog.objects.filter(Q(starttime__date__gte=now.date()), Q(acknowledged="Pending") | Q(active=True)).order_by('-starttime')[:200]
#     serializer = AlarmLogSerializer(alarmlo, many=True)
#     return JsonResponse({"user_data":serializer.data, "status":"success"})

@login_required(login_url='/login/')
@csrf_exempt
def MtbfVsMttr(request):
    context = {}
    # print("*******")
    # now = datetime.datetime.now()
    # end_date_init = now - datetime.timedelta(days=1)
    # print("ttfdhde")
    # context['dates'] = []
    # context['mttr_aaray'] = []
    # context['mtbf_aaray'] = []
    # day_delta = datetime.timedelta(days=1)
    # context['projects'] = ProjectName.objects.all()
    # print("***dsdsds*")
    # # context['running_occured'] = EquipmentDataLog.objects.filter(tag_address__status_type="FAULT", value=False).order_by("-id")
    # # print(context['running_occured'],"**********")
    # # context['total_running_hrs'] = 0
    # # if context['running_occured']:

    # #     for i, duration_failure in enumerate(context['running_occured']):
    # #         if i < len(context['running_occured'])-1:
    # #             diff = context['running_occured'][i].logged_at_date.timestamp() - context['running_occured'][i+1].logged_at_date.timestamp()
    # #             context['total_running_hrs'] = context['total_running_hrs'] + diff
    # #     context['total_running_hrs'] = round(context['total_running_hrs']/3600, 2)   
    # # context['failure_occured'] = EquipmentDataLog.objects.filter(tag_address__status_type="FAULT", value=True).order_by("-id")
    # # context['total_failure_hrs'] = 0
    # # if context['failure_occured']:
    # #     for i, duration_failure in enumerate(context['failure_occured']):
    # #         if i < len(context['failure_occured'])-1:
    # #             diff = context['failure_occured'][i].logged_at_date.timestamp() - context['failure_occured'][i+1].logged_at_date.timestamp()
    # #             context['total_failure_hrs'] = context['total_failure_hrs'] + diff
    # #     context['total_failure_hrs'] = round(context['total_failure_hrs']/3600, 2)
    # # context['num_of_failiures'] = context['failure_occured'].count()             
    # # if context['total_failure_hrs'] > 0:
    #     # context['mttr'] = round(round(context['total_failure_hrs'], 2)/context['num_of_failiures'], 2)
    #     # context['mtbf'] =  round(round(context['total_running_hrs'], 2)/context['num_of_failiures'], 2)
    # for i in range((now - end_date_init).days):
    #     print("for loppp *********")
    #     filter_date = (now - i*day_delta).date()
    #     context['dates'].append(filter_date.strftime("%Y-%m-%d"))
    #     context['total_failure_hrs_datewise'] = 0
    #     context['total_uptime_hrs_datewise'] = 0
    #     query =EquipmentDataLog.objects.filter(tag_address__status_type="FAULT", value=True, logged_at_date__date=filter_date).order_by("-id")
    #     num_of_failiures = query.count()
    #     print(num_of_failiures)
    #     if num_of_failiures > 0:
    #         for i, duration_failure in enumerate(query):
    #             if i < len(query)-1:
    #                 diff = query[i].logged_at_date.timestamp() - query[i+1].logged_at_date.timestamp()
    #                 context['total_failure_hrs_datewise'] = context['total_failure_hrs_datewise'] + diff
    #         context['total_failure_hrs_datewise'] = round(context['total_failure_hrs_datewise']/3600, 2)
    #         context['mttr_datewise'] = round(round(context['total_failure_hrs_datewise'], 2)/num_of_failiures, 5)
    #         print(" for bbbfbdf*********** ")
    #         context['mttr_aaray'].append(context['mttr_datewise'])
    #     else:
    #         context['mttr_aaray'].append(0.00000)
        
    #     query_uptime = EquipmentDataLog.objects.filter(tag_address__status_type="FAULT", value=False).order_by("-id")

    #     if query_uptime.count() > 0 and num_of_failiures > 0:
            
    #         for i, duration_failure in enumerate(query_uptime):
    #             if i < len(query_uptime)-1:
    #                 diff = query_uptime[i].logged_at_date.timestamp() - query_uptime[i+1].logged_at_date.timestamp()
    #                 context['total_uptime_hrs_datewise'] = context['total_uptime_hrs_datewise'] + diff
    #         context['total_uptime_hrs_datewise'] = round(context['total_uptime_hrs_datewise']/3600, 2)
    #         context['mtbf_datewise'] = round(round(context['total_uptime_hrs_datewise'], 2)/num_of_failiures, 5)
    #         context['mtbf_aaray'].append(context['mttr_datewise'])
    #     else:
    #         context['mtbf_aaray'].append(0.00000)
    # print("loop ends here")
    if request.method == "POST":
        date_range = request.POST.get('data_range').split(' - ')
        start_date = datetime.datetime.strptime(date_range[0], '%Y/%m/%d %H:%M:%S')
        end_date = datetime.datetime.strptime(date_range[1], '%Y/%m/%d %H:%M:%S')
        context['dates'] = []
        context['mttr_aaray'] = []
        context['mtbf_aaray'] = []
        
        for i in range((end_date - start_date).days):
            filter_date = (start_date + i*day_delta).date()
            context['dates'].append(filter_date.strftime("%Y-%m-%d"))
            context['total_failure_hrs_datewise'] = 0
            context['total_uptime_hrs_datewise'] = 0
            query =EquipmentDataLog.objects.filter(project_name__project_name=request.POST.get('project'), facility__facility_name=request.POST.get('facility'), tag_address__status_type="FAULT", value=True, logged_at_date__date=filter_date).order_by("-id")
            num_of_failiures = query.count()
            if num_of_failiures > 0:
                
                for i, duration_failure in enumerate(query):
                    if i < len(query)-1:
                        diff = query[i].logged_at_date.timestamp() - query[i+1].logged_at_date.timestamp()
                        context['total_failure_hrs_datewise'] = context['total_failure_hrs_datewise'] + diff
                context['total_failure_hrs_datewise'] = round(context['total_failure_hrs_datewise']/3600, 2)
                context['mttr_datewise'] = round(round(context['total_failure_hrs_datewise'], 2)/num_of_failiures, 5)
                context['mttr_aaray'].append(context['mttr_datewise'])
            else:
                context['mttr_aaray'].append(0.00000)
            
            query_uptime = EquipmentDataLog.objects.filter(project_name__project_name=request.POST.get('project'), facility__facility_name=request.POST.get('facility'),  tag_address__status_type="FAULT", value=False).order_by("-id")
   
            if query_uptime.count() > 0 and num_of_failiures > 0:
                
                for i, duration_failure in enumerate(query_uptime):
                    if i < len(query_uptime)-1:
                        diff = query_uptime[i].logged_at_date.timestamp() - query_uptime[i+1].logged_at_date.timestamp()
                        context['total_uptime_hrs_datewise'] = context['total_uptime_hrs_datewise'] + diff
                context['total_uptime_hrs_datewise'] = round(context['total_uptime_hrs_datewise']/3600, 2)
                context['mtbf_datewise'] = round(round(context['total_uptime_hrs_datewise'], 2)/num_of_failiures, 5)
                context['mtbf_aaray'].append(context['mttr_datewise'])
            else:
                context['mtbf_aaray'].append(0.00000)
    print("data", context)
    return render(request, "Alarms/mttr_mtbf.html", context)

@login_required(login_url='/login/')
def HistoricAlarm(request):
    context ={}
    context['historical_alrams'] = alarmlog.objects.filter(acknowledged='Acknowledged').order_by('-starttime')
    for data in context['historical_alrams']:
        try:
            context['duration'] = data.endtime - data.starttime
            context['ack_detail'] = UserAlarmLogs.objects.get(alarmlog__id=data.id, alarmlog__acknowledged ="Acknowledged")
        except:
            pass

    return render(request, "Alarms/alarms.html", context)

@login_required(login_url='/login/')
def kep(request):
    context = {}
    data = requests.get('https://192.160.1.245:39320/iotgateway/read/?ids=TSS.TSS.Temperature.PUS_111', verify=False)
    objects =(json.loads(data.text))
    print(objects['readResults'])
    for object in objects['readResults']:
        print(object['v'])
    # now = datetime.datetime.now() - datetime.timedelta(days=50)
    # alarmlo = alarmlog.objects.filter(Q(starttime__date__gte=now.date()), Q(acknowledged="Pending") | Q(active=True)).order_by('-starttime')[:200]
    # serializer = AlarmLogSerializer(alarmlo, many=True)
    return JsonResponse(json.loads(data.text))
