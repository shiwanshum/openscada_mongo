from django.shortcuts import render
from django.core import serializers
import json, datetime
from django.core.exceptions import ObjectDoesNotExist
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.db.models import Count
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Q
import requests, urllib3
from accounts.models import UserProfile
from data_logs.models import AlarmLog,UserAlarmLog
from scada.models import *
from scada.serializers import AlarmLogSerializer
from data_logs.serializers import AlarmsLogSerializer
from data_logs.serializers import UsersAlarmLogSerializer
from django.utils.decorators import method_decorator
from django.views.generic import View
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from scada.filters import AlarmLogFilter
from configuration.models import *
from alert.tasks import get_plc_data
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
# Create your views here.

# @login_required(login_url='/login/')
def alarmLog(request):
    context ={}
    return render(request, "scada/alarmlog.html" , context)

# # Create your views here.
# @login_required(login_url='/login/')
# def PlantOverview(request):
#     context = {}
#     return render(request,'scada/PlantOverview.html', context)


@login_required(login_url='/login/')
def pus_111_data(request, equip_slug):
    context = {}
    return render(request,'scada/pus111.html',context)

def GetAlarmLog(request):
    context = {}
    now = datetime.datetime.now() - datetime.timedelta(days=50)
    alarmlo = AlarmLog.objects.filter(starttime__date__gte=now.date(), acknowledged="Pending", active=True).order_by('-starttime')
    serializer = AlarmsLogSerializer(alarmlo, many=True)
    return JsonResponse({"user_data":serializer.data, "status":"success"})    

@login_required(login_url='/login/')
def HistoricAlarm(request):
    context ={}
    context['facilities'] = FacilityName.objects.all()
    # context['ios'] = AlarmLog.objects.all()
    # context['historical_alrams'] = alarmlog.objects.filter(acknowledged='Acknowledged').order_by('-starttime')
    # for data in context['historical_alrams']:
    #     try:
    #         context['duration'] = data.endtime - data.starttime
    #         context['ack_detail'] = UserAlarmLogs.objects.get(alarmlog__id=data.id, alarmlog__acknowledged ="Acknowledged")
    #     except:
    #         pass
    return render(request, "scada/alarms.html", context)


@login_required(login_url='/login/')
def AssetManagement(request):
    context = {}
    # facility = Plantfacility.objects.all()
    # assets = PlantMimicsSerializer(instance=facility, many=True)
    # context['assets'] = assets.data
    # context['maintenance_histories'] = Equipment_maintenance_history.objects.filter(last_maintained_field__equip_id__slug='pus_111')
    return render(request,'scada/check.html', context)  

def graphics_design(request):
    context = {}
    return render(request,'scada/graphics.html', context)    


############ SHEET METAL LINE ###################

@login_required(login_url='/login/')
def sml_oven(request):
    context = {}
    if request.is_ajax():
        
        context['bool_data']= get_plc_data_kep("SML_OVEN","SHEET_METAL_LINE","bool")
        context['float_data']= get_plc_data_kep("SML_OVEN","SHEET_METAL_LINE","float")
        context['word_data']= get_plc_data_kep("SML_OVEN","SHEET_METAL_LINE","word")
        return JsonResponse(context, safe=False)
    return render(request,'scada/sml_oven.html', context)

@csrf_exempt
@login_required(login_url='/login/')
def sml_edoverview(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("SML_ED","SHEET_METAL_LINE","bool")
        context['float_data']= get_plc_data_kep("SML_ED","SHEET_METAL_LINE","float")
        return JsonResponse(context, safe=False)
    return render(request, "scada/sml_edoverview.html", context)


@csrf_exempt
@login_required(login_url='/login/')
def sml_pretreatment(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("SML_PRETREATMENT","SHEET_METAL_LINE","bool")
        context['float_data']= get_plc_data_kep("SML_PRETREATMENT","SHEET_METAL_LINE","float")
        return JsonResponse(context, safe=False)
    return render(request, "scada/sml_pretreatment.html", context)



############ TOP COAT LINE ###################

@login_required(login_url='/login/')
def tcl_booth(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("TCL_BOOTH","TOP_COAT_LINE","bool")
        context['float_data']= get_plc_data_kep("TCL_BOOTH","TOP_COAT_LINE","float")
        return JsonResponse(context, safe=False)
    return render(request,'scada/tcl_booth.html',context)



@login_required(login_url='/login/')
def tcl_asu(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("TCL_BOOTH","TOP_COAT_LINE","bool",'TCL_AIR_SUPPLY_UNIT')
        context['float_data']= get_plc_data_kep("TCL_BOOTH","TOP_COAT_LINE","float",'TCL_AIR_SUPPLY_UNIT')
        context['word_data']= get_plc_data_kep("TCL_BOOTH","TOP_COAT_LINE","word",'TCL_AIR_SUPPLY_UNIT')
        return JsonResponse(context, safe=False)
    return render(request,'scada/tcl_asu_over.html', context) 


@login_required(login_url='/login/')
def tcl_sludger(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("TCL_BOOTH","TOP_COAT_LINE","bool",'TCL_SLUDGER')
        context['float_data']= get_plc_data_kep("TCL_BOOTH","TOP_COAT_LINE","float",'TCL_SLUDGER')
        return JsonResponse(context, safe=False)
    return render(request,'scada/tcl_sludger.html', context)        


@login_required(login_url='/login/')
def tcl_topoven(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("TCL_OVEN","TOP_COAT_LINE","bool")
        context['float_data']= get_plc_data_kep("TCL_OVEN","TOP_COAT_LINE","float")
        context['word_data']= get_plc_data_kep("TCL_OVEN","TOP_COAT_LINE","word")
        return JsonResponse(context, safe=False)
    return render(request,'scada/tcl_oventop.html')


############ CHASSIS LINE ###################

@login_required(login_url='/login/')
def chassis_booth(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("CL_BOOTH","CHASSIS_LINE","bool")
        context['float_data']= get_plc_data_kep("CL_BOOTH","CHASSIS_LINE","float")
        return JsonResponse(context, safe=False)
    return render(request,'scada/chassis_booth.html', context)       

@login_required(login_url='/login/')
def chassis_line_asu(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("CL_BOOTH","CHASSIS_LINE","bool",'CL_AIR_SUPPLY_UNIT')
        context['float_data']= get_plc_data_kep("CL_BOOTH","CHASSIS_LINE","float",'CL_AIR_SUPPLY_UNIT')
        return JsonResponse(context, safe=False)
    return render(request,'scada/chasis_line_asu.html', context)

@login_required(login_url='/login/')
def chassis_line_sludger(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("CL_BOOTH","CHASSIS_LINE","bool",'CL_SLUDGER')
        context['float_data']= get_plc_data_kep("CL_BOOTH","CHASSIS_LINE","float",'CL_SLUDGER')
        return JsonResponse(context, safe=False)
    return render(request,'scada/chasis_line_sludger.html', context)    

@login_required(login_url='/login/')
def chassis_dry_oven(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("CL_DRY_OFF_OVEN","CHASSIS_LINE","bool")
        context['float_data']= get_plc_data_kep("CL_DRY_OFF_OVEN","CHASSIS_LINE","float")
        context['word_data']= get_plc_data_kep("CL_DRY_OFF_OVEN","CHASSIS_LINE","word")
        return JsonResponse(context, safe=False)
    return render(request,'scada/chasis_dry_oven.html', context)    

@login_required(login_url='/login/')   
def chassis_top_coat_oven(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("CL_TOP_COAT_OVEN","CHASSIS_LINE","bool")
        context['float_data']= get_plc_data_kep("CL_TOP_COAT_OVEN","CHASSIS_LINE","float")
        context['word_data']= get_plc_data_kep("CL_TOP_COAT_OVEN","CHASSIS_LINE","word")
        return JsonResponse(context, safe=False)
    return render(request,'scada/chasis_top_coat_oven.html')


@login_required(login_url='/login/')
def chassis_pt(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("CL_PRETREATMENT","CHASSIS_LINE","bool")
        context['float_data']= get_plc_data_kep("CL_PRETREATMENT","CHASSIS_LINE","float")
        return JsonResponse(context, safe=False)
    return render(request,'scada/chassis_pt.html', context)             


################### CONVEYOR LAYOUT

@login_required(login_url='/login/')
def conveyor(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("CL_CONVEYOR","CHASSIS_LINE","bool")
        context['float_data']= get_plc_data_kep("CL_CONVEYOR","CHASSIS_LINE","float")
        context['word_data']= get_plc_data_kep("CL_CONVEYOR","CHASSIS_LINE","word")
        return JsonResponse(context, safe=False)
    return render(request,'scada/conveyor_layout.html', context)

def emer_conveyor(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_alarm_kep_data("CL_CONVEYOR","CHASSIS_LINE","bool")
        # context['float_data']= get_plc_data_kep("CL_CONVEYOR","CHASSIS_LINE","float")
        return JsonResponse(context, safe=False)
    return render(request,'scada/conveyor_emrg_pause.html', context)    

@login_required(login_url='/login/')
def plc_conveyor(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("SML_OVEN","SHEET_METAL_LINE","bool", "SML_CONVEYOR")
        context['float_data']= get_plc_data_kep("SML_OVEN","SHEET_METAL_LINE","float", "SML_CONVEYOR")
        return JsonResponse(context, safe=False)
        
    return render(request,'scada/conveyor_plc.html', context) 

@login_required(login_url='/login/')
def plb_conveyor(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("TCL_OVEN","TOP_COAT_LINE","bool", "TCL_CONVEYOR")
        context['float_data']= get_plc_data_kep("TCL_OVEN","TOP_COAT_LINE","float", "TCL_CONVEYOR")
        
        return JsonResponse(context, safe=False)

    return render(request,'scada/conveyor_plb.html', context)    


#################    GENERAL LAYOUT
@login_required(login_url='/login/')
def sheetmetal_layout(request):
    context = {}
    return render(request,'scada/layout_Sheetmetal_line.html', context) 

@login_required(login_url='/login/')
def chassisline_layout(request):
    context = {}
    return render(request,'scada/layout_Chassis_line.html', context)

#################  ANDON SYSTEM

def andon_paint_area(request):
    context = {}
    
    if request.is_ajax():
        context['bool_data1']= get_plc_data_kep("CL_CONVEYOR","CHASSIS_LINE","bool","CL_ANDON")
        context['bool_data2']= get_plc_data_kep("TCL_OVEN","TOP_COAT_LINE","bool","AND_PLB")
        context['bool_data3']= get_plc_data_kep("SML_OVEN","SHEET_METAL_LINE","bool","AND_PLC")
        context['word_data']= get_plc_data_kep("CL_CONVEYOR","CHASSIS_LINE","word","AND_FAF2")
        return JsonResponse(context, safe=False)
    return render(request,'scada/andon_paint_area.html', context) 
    
def andon_mar1(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("CL_CONVEYOR","CHASSIS_LINE","bool","AND_MAR1")
        return JsonResponse(context, safe=False)
    return render(request,'scada/andon_mar1.html', context)    

def andon_mar2(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("CL_CONVEYOR","CHASSIS_LINE","bool","AND_MAR2")
        return JsonResponse(context, safe=False)
    return render(request,'scada/andon_mar2.html', context) 

def andon_faf1(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("CL_CONVEYOR","CHASSIS_LINE","bool","AND_FAF1")
        return JsonResponse(context, safe=False)
    return render(request,'scada/andon_faf1.html', context)    

def andon_faf2(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("CL_CONVEYOR","CHASSIS_LINE","bool","AND_FAF2")
        context['word_data']= get_plc_data_kep("CL_CONVEYOR","CHASSIS_LINE","word","AND_FAF2")
        # context['float_data']= get_plc_data_kep("CL_CONVEYOR","CHASSIS_LINE","float")
        return JsonResponse(context, safe=False)
    return render(request,'scada/andon_faf2.html', context)            

####################

class CurrentAlarmsViewSet(viewsets.ModelViewSet):
    queryset = alarmlog.objects.all().order_by('-starttime')
    serializer_class = AlarmsLogSerializer
    
    
    
    @action(detail=False, methods=['post'])
    def get_AlarLogmDateRangeDataTable(self, request):
        from_date = datetime.datetime.strptime(request.data.get('from_date'), '%Y-%m-%d')
        to_date =   datetime.datetime.strptime(request.data.get('to_date'),  '%Y-%m-%d')
        data = AlarmLogFilter({'starttime_at_after': from_date.date(), "starttime_at_before":to_date.date()})
        queryset = data.qs.order_by('-logged_at')
        serializer_class = self.serializer_class(queryset, many=True)
        return Response(serializer_class.data)

class UsersAlarmLogViewSet(viewsets.ModelViewSet):

            queryset=UserAlarmLog.objects.all()
            serializer_class =UsersAlarmLogSerializer
            



def get_plc_data_kep(fac_name,project_name, data_type,remote_fac_name=None):
    
    project = ProjectName.objects.get(project_name=project_name)
    if remote_fac_name is not None:
        facility = FacilityName.objects.get(facility_name=remote_fac_name)
        tags = EquipTagsList.objects.filter(facility_name=facility, project_name=project, data_type=data_type)
        
    else:
        facility = FacilityName.objects.get(facility_name=fac_name)
        tags = EquipTagsList.objects.filter(facility_name=facility, project_name=project, data_type=data_type)
        

    get_url = KepwareModel.objects.last()
    data_val = []
    response = ""
    for tag in tags:
        data_val.append(tag.tag_address)
    url = 'https://'+get_url.ip_address+'/iotgateway/read/?'
    
    tag_list = ["ids=TIPS." + str(fac_name) +".TAG_DATA."+i for i in data_val]
    
    final = [tag_list[i * 99:(i + 1) * 99] for i in range((len(tag_list) + 99 - 1) // 99 )]
    final_resp = []
    for i in final:
        tag_id_string = "&".join(i)
        try:
            req = requests.get(url+tag_id_string, verify=False).text
            if req:
                response = json.loads(req)
                
            

        except ObjectDoesNotExist:
            raise Http404  
        if response != "":
            
            kep_resp = response['readResults']
            for i in kep_resp:
                eq_id = i['id'].replace("TIPS."+str(fac_name)+".TAG_DATA.", "")
                # status_type = eq_id.split("_")[2]
                status_type = EquipTagsList.objects.get(tag_address=eq_id)
                tag_id = eq_id.split("_",4)[0:3]
                tag_id = '_'.join(tag_id)
                if i['v']=="":
                    # print(i)
                    value=i['v']
                else:
                    value = round(i['v'], 2)
                
                final_resp.append({'tag_data':eq_id,'tag_id':tag_id,'value':value, 'status_type':status_type.status_type})
                # print(len(final_resp))
            
    return final_resp

def get_plc_alarm_kep_data(fac_name,project_name, data_type):
    
    project = ProjectName.objects.get(project_name=project_name)
    facility = FacilityName.objects.get(facility_name=fac_name)
    tags = AlarmList.objects.filter(facility_name=facility, project_name=project)
        

    get_url = KepwareModel.objects.last()
    data_val = []
    response = ""
    for tag in tags:
        data_val.append(tag.tag_address)
    url = 'https://'+get_url.ip_address+'/iotgateway/read/?'
    
    tag_list = ["ids=TIPS." + str(fac_name) +".ALARMS."+i for i in data_val]
    
    final = [tag_list[i * 99:(i + 1) * 99] for i in range((len(tag_list) + 99 - 1) // 99 )]
    final_resp = []
    for i in final:
        tag_id_string = "&".join(i)
        try:
            req = requests.get(url+tag_id_string, verify=False).text
            if req:
                response = json.loads(req)
                
            

        except ObjectDoesNotExist:
            raise Http404  
        if response != "":
            
            kep_resp = response['readResults']
            for i in kep_resp:
                eq_id = i['id'].replace("TIPS."+str(fac_name)+".ALARMS.", "")
                # status_type = eq_id.split("_")[2]
                # status_type = EquipTagsList.objects.get(tag_address=eq_id)
                tag_id = eq_id.split("_",4)[0:3]
                tag_id = '_'.join(tag_id)
                if i['v']=="":
                    # print(i)
                    value=i['v']
                else:
                    value = round(i['v'], 2)
                
                final_resp.append({'tag_data':eq_id,'tag_id':tag_id,'value':value, })
                # print(len(final_resp))
            
    return final_resp

def get_plc_process_data(fac_name,project_name, data_type,remote_fac_name=None):
    
    project = ProjectName.objects.get(project_name=project_name)
    if remote_fac_name is not None:
        facility = FacilityName.objects.get(facility_name=remote_fac_name)
        tags = EquipTagsList.objects.filter(facility_name=facility, project_name=project, data_type=data_type)
        
    else:
        facility = FacilityName.objects.get(facility_name=fac_name)
        tags = EquipTagsList.objects.filter(facility_name=facility, project_name=project, data_type=data_type)
        

    get_url = KepwareModel.objects.last()
    data_val = []
    response = ""
    for tag in tags:
        data_val.append(tag.tag_address)
    url = 'https://'+get_url.ip_address+'/iotgateway/read/?'
    
    tag_list = ["ids=TIPS." + str(fac_name) +".TAG_DATA."+i for i in data_val]
    
    final = [tag_list[i * 99:(i + 1) * 99] for i in range((len(tag_list) + 99 - 1) // 99 )]
    final_resp = []
    for i in final:
        tag_id_string = "&".join(i)
        try:
            req = requests.get(url+tag_id_string, verify=False).text
            if req:
                response = json.loads(req)
                
            

        except ObjectDoesNotExist:
            raise Http404  
        if response != "":
            
            kep_resp = response['readResults']
            for i in kep_resp:
                eq_id = i['id'].replace("TIPS."+str(fac_name)+".TAG_DATA.", "")
                # status_type = eq_id.split("_")[2]
                status_type = EquipTagsList.objects.get(tag_address=eq_id)
                tag_id = eq_id.split("_",4)[0:3]
                tag_id = '_'.join(tag_id)
                if i['v']=="":
                    # print(i)
                    value=i['v']
                else:
                    value = round(i['v'], 2)
                
                final_resp.append({'tag_data':eq_id,'tag_id':tag_id,'value':value, 'status_type':status_type.status_type})
    
            
    return final_resp

@login_required(login_url='/login/')
def RO_LAYOUT(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("RO","RO_DM_UF","bool","RO")
        return JsonResponse(context, safe=False)
    return render(request,'scada/ro_system.html', context)  

@login_required(login_url='/login/')
def UF_LAYOUT(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("RO","RO_DM_UF","bool","UF")
        return JsonResponse(context, safe=False)
    return render(request,'scada/uf_system.html', context)  

@login_required(login_url='/login/')
def DM_LAYOUT(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("RO","RO_DM_UF","bool","DM")
        return JsonResponse(context, safe=False)
    return render(request,'scada/dm_system.html', context)  

@login_required(login_url='/login/')
def DM_LAYOUT2(request):
    context = {}
    if request.is_ajax():
        context['bool_data']= get_plc_data_kep("RO","RO_DM_UF","bool","DM")
        return JsonResponse(context, safe=False)
    return render(request,'scada/dm_system_pg2.html', context)  

def Consumption(request):
    context = {}
    return render(request,'consumption.html', context)    