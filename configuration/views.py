from django.shortcuts import render,  HttpResponse, HttpResponseRedirect
from .forms import TagForm
from configuration.models import *
from django.core.exceptions import ObjectDoesNotExist
from django.contrib.auth.decorators import login_required
import csv, os
from django.core.files.storage import FileSystemStorage
import pandas as pd
from django.views.generic import TemplateView
from alarm.models import alarmlist
from PlantMimics.models import PlantEquipments, Plantfacility
from django.http import Http404
from configuration.forms import *
from alert.models import Alert
from configuration.utils.utils import UploadFile
from accounts.models import UserLevel

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))



class Configuration(TemplateView):
    template_name = 'Configuration/step2.html'

    context = {}
    context['step'] = {}
    def get(self,  request):
        context = {}
        context['projects'] = ProjectName.objects.all()
        context['facilities'] = FacilityName.objects.all() 
        context['equip'] = EquipmentList.objects.all()
        context['taglist'] = EquipTagsList.objects.all()
        context['alarmlist'] = AlarmList.objects.all()
        context['modules'] = ItipsModules.objects.all() 
        if context['projects'] and context['facilities'] and  context['equip'] and context['taglist'] and context['alarmlist']:
            context['step']={ "step_1": True, "step_2": True, "step_3": True, "step_4": True}
        elif context['projects'] and context['facilities'] and  context['equip'] and context['taglist']:
            context['step']={ "step_1": True, "step_2": True, "step_3": True}
        elif context['projects'] and context['facilities'] and  context['equip']:
            context['step']={ "step_1": True, "step_2": True}
        elif context['facilities']:
            context['step']={ "step_1": True,}
        return self.render_to_response(context)

    def post(self, request):
        context ={}
        
        if 'project' in request.POST:
            self.context['step']={**self.context['step'], **{'step_11': True}}
            
        elif 'facility' in request.POST:
            self.context['step']={**self.context['step'], **{'step_12': True}}
        
        elif 'equip' in request.POST:
            self.context['step']={**self.context['step'], **{'step_2': True}}
                    
        elif 'taglist' in request.POST:
            self.context['step']={**self.context['step'], **{'step_3': True}}

        elif 'alarmlist' in request.POST:
            self.context['step']={**self.context['step'], **{'step_4': True}}

        elif 'modules' in request.POST:
            self.context['step']={**self.context['step'], **{'step_5': True}}    
       
        context[ 'step'] =self.context['step']
        return self.render_to_response(context)


@login_required(login_url='/login/')
def BulkUpdate(request):
    context = {}
    if request.method == 'POST' :
        if 'alarmio' in request.FILES:
            myfile = request.FILES['alarmio']
            fs = FileSystemStorage()
            filename = fs.save(myfile.name,  myfile)
            uploaded_file_url = fs.re_path(filename)
            with open(BASE_DIR + uploaded_file_url,"r") as file:
                Reader = csv.reader(file, delimiter=',')
                headers = next(Reader)
                for row in Reader:
                     alarmlist.objects.create(id=row[0], type=row[1], zone=row[2], i_o=row[3], name=row[4], priority=row[5])
                     print("saved")

        elif 'plant_parts' in request.FILES:
            myfile = request.FILES['alarmio']
            fs = FileSystemStorage()
            filename = fs.save(myfile.name,  myfile)
            uploaded_file_url = fs.re_path(filename)
            with open(BASE_DIR + uploaded_file_url,"r") as file:
                Reader = csv.reader(file, delimiter=',')
                headers = next(Reader)
                for row in Reader:
                     PlantEquipments.objects.create(
                            name=row[0],
                            facility=row[1],
                            zone_of_facility=row[2],
                            type=row[3],
                            active=row[4],
                            equip_name=row[5],
                            qr_image=row[6],
                            qr_image_cdn= row[7],
                            image= row[8],
                            image_cdn= row[9],
                            des= row[10],
                            spec= row[11],
                            acc= row[12],
                            model= row[13],
                            manf= row[14],
                            agent= row[15],
                            made_in= row[16],
                            width= row[17],
                            height= row[18],
                            length= row[19],
                            volume= row[20],

                     )
                     print("saved")
        # return render(request, 'Configuration/bulkupdate.html', {
            #     'uploaded_file_url': uploaded_file_url,
            # },context)


    return render(request, 'Configuration/bulkupdate.html',context)


def Alertconfig(request):
    context={}
    context['projects'] = ProjectName.objects.all()
    context['alerts'] = Alert.objects.all()
    context['user_levels'] = UserLevel.objects.all()
    if request.method == "POST":
        min_value, max_value = '', ''
        sms, email = False, False
        # print('sms' in request.POST.getlist('checks[]'), '*****')
        equip_detail = EquipTagsList.objects.get(tag_address=request.POST.get('tag_add'))
        if 'min_value' in request.POST:
            min_value = request.POST.get('min_value')

        if 'max_value' in request.POST:
            max_value = request.POST.get('max_value')

        if 'sms' in request.POST.getlist('checks[]'):
            sms = True 

        if 'email' in request.POST.getlist('checks[]'):
            email = True      

        alert_object = Alert.objects.get_or_create(
            tag_address = equip_detail,
            tag_description = equip_detail.tag_description,
            min_value = min_value,
            max_value = max_value,
            sms = sms,
            sms_level = request.POST.get('sms_level'),
            email = email,
            email_level = request.POST.get('email_level'),
            # push = request.POST.get(''),
            # checkbox = request.POST.get(''),
        )
        return HttpResponseRedirect('/alerts/')
    return render(request, 'Configuration/alertconfig.html', context)

def Tssconfig(request):
    context={}
    return render(request, 'Configuration/tssconfig.html', context)    

@login_required(login_url='/login/')
def Addfacility(request):
    if request.method == 'POST':
        if 'single_data' in request.POST:
            facility =  Plantfacility()
            facility.facility_name = request.POST.get('fac_name')
            facility.client_name = request.POST.get('client_name')
            facility.save()
        
        elif 'plant_facility' in request.FILES:
            myfile = request.FILES['plant_facility']
            fs = FileSystemStorage()
            filename = fs.save(myfile.name,  myfile)
            uploaded_file_url = fs.re_path(filename)
            with open(BASE_DIR + uploaded_file_url,"r") as file:
                Reader = csv.reader(file, delimiter=',')
                headers = next(Reader)
                for row in Reader:
                     Plantfacility.objects.create(facility_name=row[0], client_name=row[1])
                    #  print("saved")
        
        
    return HttpResponseRedirect('/openscada-configuration/')

    
def userlevelconfig(request):
    context = {}
    return render(request, 'Configuration/userlevelconfig.html', context)
