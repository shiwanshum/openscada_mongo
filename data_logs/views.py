from django.shortcuts import render,  HttpResponse, HttpResponseRedirect
from django.http import JsonResponse
from data_logs.models import AlarmLog, ScriptLog
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
import datetime,json, threading
from django.db.models import Q
from data_logs.models import AlarmLog,EquipmentDataLog, ExportReportLogs
from scada.serializers import AlarmLogSerializer
from data_logs.serializers import ScriptLogSerializer, EquipmentDataLogSerializer
from configuration.models import *
from rest_framework.response import Response
from configuration.serializers import EquipmentTagListSerializer
import random, calendar
from api.ExportReportView import ReportsAPI, Report 
from rest_framework.decorators import api_view
from reports.models import shiftsTable

tag_address_array =[]
# Create your views here.

@login_required(login_url='/login/')
@csrf_exempt
def AlarmLogs(request):
    context = {}
    # now = datetime.datetime.now() - datetime.timedelta(days=50)
    # alarmlog =AlarmLog.objects.filter (Q(starttime__date__gte=now.date()), Q(acknowledged="Pending") | Q(active=True)).order_by('-starttime')[:200]
    # serializer = AlarmLogSerializer(alarmlog, many=True)
    # context['data']= serializer.data
    return render(request,'scada/alarmlog.html',context)


@login_required(login_url='/login/')
def HistoricAlarm(request):
    context ={}
    historical_alrams = AlarmLog.objects.all()
    serializer = AlarmLogSerializer(historical_alrams, many=True)
    context['data']= serializer.data
    return render(request, "scada/alarms.html", context)

def AlarmData(request):
    # context = {}
    now = datetime.datetime.now() - datetime.timedelta(days=50)
    alarmlog =AlarmLog.objects.filter (Q(starttime__date__gte=now.date()), Q(acknowledged="Pending") | Q(active=True)).order_by('-starttime')[:200]
    serializer = AlarmLogSerializer(alarmlog, many=True)
    data= serializer.data
    return JsonResponse(data, safe=False)

@login_required(login_url='/login/')
def script_log_data(request):
    # context={}
    # context['maint_log'] = ScriptLog.objects.all()
    return render(request,'scada/maintenance_log.html')   
    
@login_required(login_url='/login/')
def log_data(request, exportreport=None):
    context={}
    if exportreport and request.POST:
        month_year_string = request.POST.get('month').split('-')
        reportlog_object = ExportReportLogs.objects.get_or_create(generated_for=request.POST.get('type')+' '+month_year_string[1]+' '+month_year_string[0],
                                            generated_by = request.user.username)
        shifts = shiftsTable.objects.all()
        num_days = calendar.monthrange(int(month_year_string[0]), int(month_year_string[1]))[1]

        days = [datetime.date(int(month_year_string[0]), int(month_year_string[1]), day) for day in range(1, num_days+1)]
        min_shift_min='00'
        max_shift_min='30'
        report = threading.Thread(target=Report,args=(shifts, days, min_shift_min, max_shift_min, month_year_string[1], month_year_string[0], request.POST.get('type'), reportlog_object))
        report.start()
        context['report_log'] = ExportReportLogs.objects.all()
    elif exportreport:
        context['report_log'] = ExportReportLogs.objects.all()
        return render(request,'scada/new_html.html', context)
    return render(request,'scada/new_html.html', context)

@login_required(login_url='/login/')
def ip_data(request):
    context={}
    context['facility'] = FacilityName.objects.all()
    return render(request,'scada/ip_status.html',context)
    
@csrf_exempt
def export_data(request):
    context ={}
    context['project'] = ProjectName.objects.all()
    context['facility'] = FacilityName.objects.all()

    return render(request,'scada/export_data.html',context)

def equip_log(response):
    timestamp = datetime.datetime.now().strftime('%y-%m-%d_%H:%M:%S')
    values =  response['readResults']
    print("here",values)
    for val in values:
        ids = val['id'].split('.')
        ids = ids[-1]
        print(ids)

        if val['r'] == 'Tag quality is bad.':
            print("Invalid Tag Address")
             
        else:
            tag_obj = EquipTagsList.objects.get(tag_address=ids)
            equip_log=EquipmentDataLog()
            equip_log.tag_address=tag_obj
            equip_log.value=val['v']
            equip_log.equip_id=tag_obj.equip_id
            equip_log.facility=tag_obj.facility_name
            equip_log.project_name=tag_obj.project_name
            equip_log.equip_name=tag_obj.equip_id.equip_name
            equip_log.active=True
            equip_log.logged_at= timestamp
            equip_log.logged_at_date= datetime.datetime.now()
            print("&&&&&&&&&&&&&&&&&&&&&&&&&&",equip_log.value)
            equip_log.save()
            
    print('equip data logged')
    return True        

def get_equip_list(request):

    # def get(self,request, format=None):
        
        equip_list =EquipTagsList.objects.all().values('tag_address').exclude(tag_description="SPARE").exclude(data_type="bool")
        serializer = EquipmentTagListSerializer(equip_list, many=True)
        
        
        
        
        for i in equip_list:
            print("*****************************",i['tag_address'])
            print("hsjdsjdhsjhd",i.values())
            value = round(random.uniform(1, 50), 0)
            response = {"readResults": []}
            response['readResults'].append(
                    {"id": i['tag_address'], "s": "true", "r": "",
                     "v": value, "t": ""}
                )
            equip_log(response)


def get_equip_list_bool(request):

    # def get(self,request, format=None):
        
        equip_list =EquipTagsList.objects.all().values('tag_address').exclude(tag_description="SPARE").exclude(data_type="word").exclude(data_type="float")
        serializer = EquipmentTagListSerializer(equip_list, many=True)
        
        
        
        
        for i in equip_list:
            print("*****************************",i['tag_address'])
            print("hsjdsjdhsjhd",i.values())
            value = random.choice([True, False])
            response = {"readResults": []}
            response['readResults'].append(
                    {"id": i['tag_address'], "s": "true", "r": "",
                     "v": value, "t": ""}
                )
            equip_log(response)
 


def get_alarm_list(request):

    
        alarm_list =AlarmList.objects.all().exclude(alarm_text="SPARE")
        
        for i in range(len(alarm_list)):
            tag_list = []
            for tag_add in  alarm_list:
               
                tag_list.append("ids=TIPS." + tag_add.facility_name.facility_name +"."+ tag_add.tag_address)
                tag_id_string="&".join(tag_list)
                value = random.randint(0, 1)
                
                response = {"readResults": []}
                response['readResults'].append(
                        {"id": tag_add.tag_address, "s": "true", "r": "",
                         "v": value, "t": ""}
                    )
                alarm_log(response)

        return  HttpResponse("logged")     

def alarm_log(response):
    timestamp = datetime.datetime.now().strftime('%y-%m-%d_%H:%M:%S')
    # tag_address_array = []
    for tag_add in response['readResults']:
        
        
       
        ids = tag_add['id'].split('.')
        ids = ids[-1]
        

        tag_obj = AlarmList.objects.get(tag_address=ids)
        
        TAA =  tag_add['v']
        if(TAA == 1 and tag_obj.tag_address not in tag_address_array):
            alarm_log=AlarmLog()
            alarm_log.type='good'
            alarm_log.zone='zone1'
            alarm_log.i_o=tag_obj.tag_address
            alarm_log.name=tag_obj.alarm_text
            alarm_log. priority=tag_obj.priority
            alarm_log.starttime= datetime.datetime.now()
            alarm_log.acknowledged= 'Pending'
            alarm_log.active=True
            alarm_log.save()
            tag_address_array.append(tag_obj.tag_address)
            

        elif(TAA == 0):
            
            try:
                 alarm_log =AlarmLog.objects.filter(i_o=tag_obj.tag_address,active=True).update(active=False,endtime = datetime.datetime.now())
                 
                 # alarm_log.active =False
                 # alarm_log.endtime = datetime.datetime.now()
                 # alarm_log.update()
                 tag_address_array.remove(tag_obj.tag_address)  
            except:
                 pass


    # print('alarm data logged')
    return True