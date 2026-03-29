import pyqrcodeng
from PlantMimics import models
from configuration.models import *
from accounts.models import UserProfile
from django.contrib.auth.models import User
import os, mimetypes
import pandas as pd
import csv
from django.shortcuts import render,  HttpResponse, HttpResponseRedirect
from PIL import Image
from django.core.files import File
from api.utils import RightSidePanelData
from qr.models import EquipmentMaintenance, EquipmentMaintenanceHistory,QrCodeIp
from django.contrib.auth.decorators import login_required
import datetime
from django.core.mail import EmailMessage
from django.http import JsonResponse
from configuration.utils.utils import activity_mail
from data_logs.models import * 
from alert.tasks import send_schedule_email
import threading                                                                  
import glob
from fpdf import FPDF
from django.conf import settings
from wsgiref.util import FileWrapper
from data_logs.serializers import AlarmsLogSerializer


def qr_code(request):
    print("Enetered QR Code Function")
    list1 = ['ACCESSORIES','AGIGATOR','AIR_SHOWER','AUTO_VALVE','BALL_VaLVE','BLADE','BRUSH','CANVAS','COLLECTOR','CONTROL_VALVE','CYLINDER','DAMPER','DETECTOR','DOOR','FILTER','FITER','FLOAT_VALVE','GAS_TRAIN','GENERATOR','HEAT_EXCHANGER','HEATOR','HOIST','INDICATOR','INVERTER','LIGHT','MAT','NOZZLE','PLUG','PRESSURE_GAUGE','SILENCER','SENSOR','SOLENOID_VALVE','SWITCH','Utility','MOTOR','System','Conveyor']
    list2 = ["CL_ANDON", "AND_MAR1","AND_MAR2","AND_FAF1","AND_FAF2","AND_PLB","AND_PLC",'DM','RO','UF']
    equips = EquipmentList.objects.all().exclude(facility__facility_name__in =  list2).exclude(equip_type__in = list1)
    # equips = EquipmentList.objects.all().exclude(facility__facility_name = "CL_ANDON").exclude(facility__facility_name = "AND_MAR1")
    print(len(equips))
    ip=QrCodeIp.objects.get()
    pdf = FPDF('P','in','letter')
    pdf.add_page()
    for equip in equips:
        slug = equip.slug
        id = equip.id
        qr_code_id=equip.equip_id
        qr_code_name=equip.equip_name
        qr_code_fac = equip.facility.facility_name
        tags_arr =[]
        tags=EquipTagsList.objects.filter(equip_id__equip_id=qr_code_id).exclude(equip_id__des='Utility').exclude(status_type='STATUS')
        
        for tag in tags:
            if tag.equip_id.equip_name not in tags_arr:
                # print(tag)
                tags_arr.append(qr_code_name)
                print("qr code ............................................................")
                url_data = ("http://"+str(ip)+"/qr/PreTreatmentOverview/" + str(tag.equip_id.slug))
                qr = pyqrcodeng.create(url_data)
                BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
                qr.png("static/qr_code/"+ str(tag.equip_id.slug) +".png", scale=6, module_color=[0,0,255,128])
                update_row = EquipmentList.objects.get(id=id)
                f = open( "static/qr_code/"+ str(tag.equip_id.slug)  + ".png" , "rb")  
                update_row.qr_image = File(f)
                update_row.save()
                print("qr Code printed ...................................................................")
                pdf.image("static/qr_code/"+ str(tag.equip_id.slug) +".png" ,w=1.0, h=1.0)
                pdf.set_font('Arial', 'B', 8)
                # qr_code=myFile.split('/')[-1].upper().replace('.PNG','')
                pdf.cell(0.0, -0.8, qr_code_id ,0,0,'C')
                pdf.ln(0.25)
                pdf.cell(0.0, -0.8, qr_code_fac ,0,0,'C')
                pdf.ln(0.25)
                pdf.cell(0.0, -0.8, qr_code_name,0,0,'C')
                pdf.ln(0.25)
                
            else:
                pass    
            

    pdf.output("media/Qr_Code.pdf", "F")
    file_path = settings.MEDIA_ROOT +'/Qr_Code.pdf'
    file_wrapper = FileWrapper(open(file_path,'rb'))
    file_mimetype = mimetypes.guess_type(file_path)
    response = HttpResponse(file_wrapper, content_type=file_mimetype )
    response['X-Sendfile'] = file_path
    response['Content-Length'] = os.stat(file_path).st_size
    response['Content-Disposition'] = 'attachment; filename=Qr_Code.pdf'
    return response

    # return HttpResponse("Qr code")

@login_required(login_url='/login/')
def equip_data(request, slug, fac_name):
    context={}
    context['slug'] = slug
    context['maintenance'] = EquipmentMaintenance.objects.filter(equip_id__slug=slug)
    context['equip_schedule'] = EquipmentMaintenanceHistory.objects.filter(last_maintained_field__equip_id__slug=slug)
    context['equip_detail'] = EquipmentList.objects.get(slug=slug)

    return render(request,'scada/pus111.html',context)


def get_equip(request,fac_name):
    equipment = EquipmentList.objects.filter(facility__facility_name=fac_name).values('equip_id','equip_name')
    eq_list = list(equipment)
    return JsonResponse(eq_list, safe=False)

def get_equip_tags(request,fac_name):
    if 'data_type' in request.GET:
        equipment = EquipTagsList.objects.filter(facility_name__facility_name=fac_name, data_type=request.GET.get('data_type')).values('tag_address', 'tag_description','data_type').exclude(status_type="STATUS", data_type="bool")
    else:
        equipment = EquipTagsList.objects.filter(facility_name__facility_name=fac_name).values('tag_address', 'tag_description','data_type').exclude(status_type="STATUS").exclude(data_type='bool')
    eq_list = list(equipment)
    return JsonResponse(eq_list, safe=False)

def get_alarm_tags(request,fac_name):
    alarm = AlarmList.objects.filter(facility_name__facility_name=fac_name).values('tag_address')
    alarm_list = list(alarm)
    return JsonResponse(alarm_list, safe=False)


def get_alert_equip_tags(request,fac_name):
    # if 'data_type' in request.GET:
    if request.GET.get('data_type') == "bool":
        equipment = EquipTagsList.objects.filter(facility_name__facility_name=fac_name, data_type=request.GET.get('data_type'),status_type="FAULT").values('tag_address', 'tag_description','data_type')
    else:
        equipment = EquipTagsList.objects.filter(facility_name__facility_name=fac_name, data_type=request.GET.get('data_type')).values('tag_address', 'tag_description','data_type').exclude(status_type="STATUS")
    print(equipment)
    eq_list = list(equipment)
    return JsonResponse(eq_list, safe=False)


@login_required(login_url='/login/')
def maint(request):
    context={}
    context['facility'] = FacilityName.objects.all()
    context['maintenance'] = EquipmentMaintenance.objects.all()
    context['users'] = UserProfile.objects.all()
    if request.method == "POST":
        maint_data = EquipmentMaintenance()
        maint_data.activity_name = request.POST.get('activity_name')
        maint_data.dead_line = request.POST.get('activity_schedule')
        if request.POST.get("activity_schedule") == 'weekly':
            week_from_date = request.POST.get('from_date')
            week_to_date = request.POST.get('to_date')
            maint_data.from_date=datetime.datetime.strptime(week_from_date + '-1', "%Y-W%W-%w")
            maint_data.to_date=datetime.datetime.strptime(week_to_date + '-1', "%Y-W%W-%w")

        elif request.POST.get("activity_schedule") == "monthly":
            month_from_date = request.POST.get('from_date')
            month_to_date = request.POST.get('to_date')
            maint_data.from_date=datetime.datetime.strptime(month_from_date + '-1', "%Y-%m-%d")
            maint_data.to_date=datetime.datetime.strptime(month_to_date + '-1',"%Y-%m-%d")

        elif request.POST.get("activity_schedule") == "quaterly":
            month_from_date = request.POST.get('from_date')
            month_to_date = request.POST.get('to_date')
            maint_data.from_date=datetime.datetime.strptime(month_from_date + '-1', "%Y-%m-%d")
            maint_data.to_date=datetime.datetime.strptime(month_to_date + '-1',"%Y-%m-%d")

        elif request.POST.get("activity_schedule") == "yearly":
            month_from_date = request.POST.get('from_date')
            month_to_date = request.POST.get('to_date')
            maint_data.from_date=datetime.datetime.strptime(month_from_date + '-1', "%Y-%m-%d")
            maint_data.to_date=datetime.datetime.strptime(month_to_date + '-1',"%Y-%m-%d")

        else:
            maint_data.from_date = request.POST.get('from_date')
            maint_data.to_date = request.POST.get('to_date')

        maint_data.equip_id = EquipmentList.objects.get(equip_id=request.POST.get('equip_id'))
        maint_data.user = User.objects.get(username=request.POST.get('user'))
        maint_data.assigned_to = User.objects.get(username=request.POST.get('assigned_to'))
        maint_data.save()
        user_email = UserProfile.objects.get(user__username=request.POST.get('assigned_to'))
        email_thread = threading.Thread(target=send_schedule_email, args=(maint_data.activity_name, user_email.email, maint_data.equip_id.equip_id, maint_data.created))
        email_thread.start()
        
        return HttpResponseRedirect('/qr/maint/')
    return render(request,'scada/maintenance.html',context)

@login_required(login_url='/login/')
def myactivity(request):
    context={}
    context['maintenance'] = EquipmentMaintenance.objects.filter(assigned_to=request.user)
    if request.method == 'POST':
        maint_data = EquipmentMaintenance.objects.get(id=request.POST.get('maint_id'))
        maint_data.comments = request.POST.get('comments')
        maint_data.activity_start_date = request.POST.get('activity_start_date')
        maint_data.activity_end_date = request.POST.get('activity_end_date')
        maint_data.save()
        return HttpResponseRedirect('/qr/maint/myactivity')
    return render(request,'scada/myactivitylist.html',context)

# @login_required(login_url='/login/')
# def log_data(request):
#     # context={}
#     # context['maint_log'] = ScriptLog.objects.all()
#     # return render(request,'scada/maintenance_log.html',context)
#     alarmlo = ScriptLog.objects.all()
#     serializer = AlarmLogSerializer(alarmlo, many=True)
#     return JsonResponse({"user_data":serializer.data, "status":"success"})

    
