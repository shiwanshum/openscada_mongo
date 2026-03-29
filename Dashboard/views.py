# from customer.models import Client
from configuration.models import KepwareModel
from Dashboard.models import TemplateName, TemplateFields,ProjectFacProcessFlow
import json
import pandas as pd
from datetime import date
from django.shortcuts import render, HttpResponse, HttpResponseRedirect, redirect
from django.urls import reverse
from rest_framework.response import Response
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.sessions.models import Session
from django.utils import timezone
from accounts import *
# from alarm.models import alarmlog
from django.http import JsonResponse
import csv
import io
from django.core.files.storage import FileSystemStorage
# from Configuration.models import Tag, PlantAlertConfiguration
import requests
import json
import urllib3
from accounts.models import LoginData, UserProfile
from data_logs.models import EquipmentDataLog
from Dashboard.serializers import ProjectFacProcessFlowSerializer
from datetime import datetime, timedelta
from django.core.exceptions import ObjectDoesNotExist
from configuration.models import FacilityName, ProjectName, EquipTagsList, EquipmentList
# from customer.models import Domain
from .tests import DhashboardData
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
# from .onlinenow import get_online_now
TEST = False


@login_required(login_url='/login/')
def initial_config(request):
    context = {}
    context['project_names'] = ProjectName.objects.all()
    context['facility_names'] = FacilityName.objects.all()
    context['equip_id'] = EquipmentList.objects.all()
    context['tag_list'] = EquipTagsList.objects.all()
    context['templates'] = TemplateName.objects.all()
    
    try:
        user_profile = UserProfile.objects.get(user__username=request.user.username)
    except UserProfile.DoesNotExist:
        user_profile = None
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'add_project':
            project_name = request.POST.get('project_name')
            tm_no = request.POST.get('tm_no')
            if project_name:
                proj, created = ProjectName.objects.get_or_create(
                    project_name=project_name,
                    defaults={'tm_no': tm_no}
                )
                if created:
                    context['message'] = 'Project added successfully!'
                else:
                    context['message'] = 'Project already exists!'
        
        elif action == 'upload_facility':
            if request.FILES.get('facility_csv'):
                csv_file = request.FILES['facility_csv']
                try:
                    decoded = csv_file.read().decode('utf-8')
                    io_string = io.StringIO(decoded)
                    reader = csv.DictReader(io_string)
                    count = 0
                    for row in reader:
                        try:
                            project = ProjectName.objects.get(project_name=row.get('project_name', ''))
                            fac, created = FacilityName.objects.get_or_create(
                                facility_name=row.get('facility_name', ''),
                                project_name=project,
                                defaults={
                                    'ip_address': row.get('ip_address', ''),
                                    'remote_network': row.get('remote_network', 'False') == 'True'
                                }
                            )
                            if created:
                                count += 1
                        except ProjectName.DoesNotExist:
                            continue
                    context['message'] = f'Facility CSV uploaded! {count} facilities added.'
                except Exception as e:
                    context['message'] = f'Error uploading facility CSV: {str(e)}'
        
        elif action == 'upload_equipment':
            if request.FILES.get('equipment_csv'):
                csv_file = request.FILES['equipment_csv']
                try:
                    decoded = csv_file.read().decode('utf-8')
                    io_string = io.StringIO(decoded)
                    reader = csv.DictReader(io_string)
                    count = 0
                    for row in reader:
                        try:
                            facility_name = row.get('facility', '')
                            if facility_name:
                                facility = FacilityName.objects.get(facility_name=facility_name)
                                equip, created = EquipmentList.objects.get_or_create(
                                    equip_id=row.get('equip_id', ''),
                                    equip_name=row.get('equip_name', ''),
                                    facility=facility,
                                    defaults={
                                        'slug': row.get('slug', 'none'),
                                        'zone_of_facility': row.get('zone_of_facility', ''),
                                        'equip_type': row.get('equip_type', ''),
                                        'active': row.get('active', 'True') == 'True'
                                    }
                                )
                                if created:
                                    count += 1
                        except FacilityName.DoesNotExist:
                            continue
                    context['message'] = f'Equipment CSV uploaded! {count} equipment items added.'
                except Exception as e:
                    context['message'] = f'Error uploading equipment CSV: {str(e)}'
        
        elif action == 'upload_tags':
            if request.FILES.get('tags_csv'):
                csv_file = request.FILES['tags_csv']
                try:
                    decoded = csv_file.read().decode('utf-8')
                    io_string = io.StringIO(decoded)
                    reader = csv.DictReader(io_string)
                    count = 0
                    for row in reader:
                        try:
                            equip_id_value = row.get('equip_id', '')
                            if equip_id_value:
                                equip = EquipmentList.objects.get(equip_id=equip_id_value)
                                facility = equip.facility
                                project = facility.project_name if facility else None
                                tag, created = EquipTagsList.objects.get_or_create(
                                    tag_address=row.get('tag_address', ''),
                                    equip_id=equip,
                                    defaults={
                                        'tag_description': row.get('tag_description', ''),
                                        'tag_slug': row.get('tag_slug', ''),
                                        'data_type': row.get('data_type', ''),
                                        'status_type': row.get('status_type', ''),
                                        'facility_name': facility,
                                        'project_name': project,
                                        'status': row.get('status', ''),
                                        'start_stop': row.get('start_stop', ''),
                                        'control_type': row.get('control_type', '')
                                    }
                                )
                                if created:
                                    count += 1
                        except EquipmentList.DoesNotExist:
                            continue
                    context['message'] = f'Tags CSV uploaded! {count} tags added.'
                except Exception as e:
                    context['message'] = f'Error uploading tags CSV: {str(e)}'
        
        elif action == 'save_template':
            template_name = request.POST.get('template_name')
            if template_name and user_profile:
                user_profile.template = template_name
                user_profile.save()
                return redirect('/')
        
        context['project_names'] = ProjectName.objects.all()
        context['facility_names'] = FacilityName.objects.all()
        context['equip_id'] = EquipmentList.objects.all()
        context['tag_list'] = EquipTagsList.objects.all()
        context['templates'] = TemplateName.objects.all()
    
    return render(request, 'Dashboard/initial_config.html', context)


def get_theme_data(temp_cards, request):
    
    context = {}
    try:
        theme_id = UserProfile.objects.get(user__id=request.user.id)
    except UserProfile.DoesNotExist:
        return render(request, 'layout.html')
    try:
        temp_id = TemplateName.objects.get(template_name=theme_id.template)
    except:
        return render(request, 'layout.html')
    get_url = KepwareModel.objects.get(iot_license='IOT')
    url = 'https://'+get_url.ip_address+'/iotgateway/read/?'
    try:
        url = requests.get(url + str(temp_id.temp_cards), verify=False)
    except:
        raise Http404
    resp = json.loads(url.text)
    resp = resp["readResults"]
    final_resp = []
    for i in resp:
        ids = i['id'].split('.')
        final_resp.append({ids[2]: i['v']})
    return final_resp


def get_theme_data1(request):
    context = {}

    try:
        theme_id = UserProfile.objects.get(user__id=request.user.id)
    except UserProfile.DoesNotExist:
        return None

    try:
        temp_id = TemplateName.objects.get(template_name=theme_id.template)   

    except ObjectDoesNotExist:
        raise Exception

    if TEST:
        print("ifff")
        resp = DhashboardData()
        resp = resp["readResults"]
        final_resp = []
        for i in resp:
            ids = i['id'].split('.')
            final_resp.append({ids[2]: i['v']})
            # final_resp.append({ids[3]: i['v']})

     
            
        return JsonResponse(final_resp, safe=False)
        # return final_resp
    else:
        get_url = KepwareModel.objects.get(iot_license='IOT')
        url = 'https://'+get_url.ip_address+'/iotgateway/read/?'
        tag_id = eval(temp_id.temp_cards)
        tag_id_string = "&".join(tag_id)
        try:
            url = requests.get(url + tag_id_string, verify=False,timeout=2.0)
        except requests.exceptions.Timeout as err:
            return HttpResponseRedirect("/")

        except requests.exceptions.ConnectionError as e:
            return HttpResponseRedirect("/")
        resp = json.loads(url.text)
        resp = resp["readResults"]
        final_resp = []
        for i in resp:
            ids = i['id'].split('.')
            value = round(i['v'], 2)
            # value=i['v']
            final_resp.append({ids[3]: value})
        return JsonResponse(final_resp, safe=False)


def user_dash(request):
    context = {}
    try:
        theme_id = UserProfile.objects.get(user__id=request.user.id)
    except UserProfile.DoesNotExist:
        return render(request, 'check.html', context)
    temp_id = TemplateFields.objects.get(template__id=theme_id.id)
    context['html'] = temp_id.dashboard_pref
    return render(request, 'check.html', context)

# Create your views here.


def Welcome(request):
    context = {}
    if request.user.is_authenticated:
        return HttpResponseRedirect('/')
    return render(request, 'new-landing.html', context)


@login_required(login_url='/login/')
def EditDashboard(request):
    context = {}
    context['project'] = ProjectName.objects.all()
    try:
        user_profile = UserProfile.objects.get(user__id=request.user.id)
    except UserProfile.DoesNotExist:
        user_profile = None
    if user_profile and user_profile.template:
        temp_id = TemplateName.objects.get(template_name=user_profile.template)
        context['html'] = temp_id.dashboard_html
        temp_fields = TemplateFields.objects.filter(template=temp_id)
        for i, temp_field in enumerate(temp_fields):
            context['graph_id'+str(i)] = temp_field.id
        # try:
        #     theme_data = get_theme_data1(request)
        #     context['theme_data'] = theme_data
        # except:
        #     context['theme_data'] = 'No data'
        # context['tmp_fds'] = []
        # context['tmp_fds1'] = {'pie_chart_1': [],
        #                        'pie_chart_2': [], 'pie_chart_3': []}

        # for i in temp_fields:
        #     print("edit laypoutsss", [i.card_ids])
        #     if [i.card_ids] != ['']: 
        #         data = getChartData_resp([i.card_ids])
            # if i.card_name == 'pie_chart_1' or i.card_name == 'pie_chart_2' or i.card_name == 'pie_chart_3':
            #     pie_data = data['data']
            #     pie_data_list = []
            #     for k in pie_data:
            #         pie_data_list.append({i.card_name: k['name']})
            #         data_val = list(filter(None, k['data']))
            #         list_of_floats = [float(item) for item in data_val]
                    
            #         if list_of_floats != []:
                        
            #             data_val =  [round(x) for x in list_of_floats]

            #             # for j in list(data_val):
            #             # if j > 0:
            #             avg = sum(data_val)/len(list(data_val))
                        
            #             context['tmp_fds1'][i.card_name].append(
            #                 {'value': avg, 'name': k['name']},)
            #             # else:
            #             #     context['tmp_fds1'][i.card_name].append(
            #             #         {'value': 0.0, 'name': k['name']},)
                       
            #         else:
            #             context['tmp_fds1'][i.card_name].append(
            #                 {'value': 0.0, 'name': k['name']},)
            # else:
                # context['tmp_fds'].append({i.card_name: data})
        return render(request, 'Dashboard/edit-dashboard.html', context)
    
    return render(request, 'layout.html')


# @login_required(login_url='/login/')
@login_required(login_url='/login/')
def Dashboard(request):
    context = {}
    context["project"]=ProjectName.objects.all()
    context["facility"]=FacilityName.objects.all()
  
    try:
        user_profile = UserProfile.objects.get(user__id=request.user.id)
    except UserProfile.DoesNotExist:
        user_profile = None
    if not context["project"] or not context["facility"] or not EquipmentList.objects.all() or not EquipTagsList.objects.all():
        return redirect('/configurations/')

    if user_profile and user_profile.template:
        
        temp_id = TemplateName.objects.get(template_name=user_profile.template)
        context['html'] = temp_id.dashboard_html
        temp_fields = TemplateFields.objects.filter(template=temp_id)
        for i, temp_field in enumerate(temp_fields):
            context['graph_id'+str(i)]=temp_field.id

        # try:
        #     print("first")
        #     theme_data = get_theme_data1(request.user.id)
        #     context['theme_data'] = theme_data
        # except:
        #     context['theme_data'] = 'No data'
        # context['tmp_fds'] = []

        # for temp_field in temp_fields:
        #     print("second")
        #     if [temp_field.card_ids] != ['']:
        #         data = getChartData_resp([temp_field.card_ids])
        #         print(data)
            # if i.card_name == 'pie_chart_1' or i.card_name == 'pie_chart_2' or i.card_name == 'pie_chart_3':
            #     pie_data = data['data']
            #     pie_data_list = []
            #     for k in pie_data:
            #         pie_data_list.append({i.card_name: k['name']})
            #         data_val = list(filter(None, k['data']))
            #         list_of_floats = [float(item) for item in data_val]
            #         # print(list_of_floats)
            #         if list_of_floats != []:
                        
            #             data_val =  [round(x) for x in list_of_floats]

            #             # for j in list(data_val):
            #             # if j > 0:
            #             avg = sum(data_val)/len(list(data_val))
                       
            #             context['tmp_fds1'][i.card_name].append(
            #                 {'value': avg, 'name': k['name']},)
            #             # else:
            #             #     context['tmp_fds1'][i.card_name].append(
            #             #         {'value': 0.0, 'name': k['name']},)
            #         else:
                        
            #             context['tmp_fds1'][i.card_name].append(
            #                 {'value': 0.0, 'name': k['name']},)
            # else:
                # context['tmp_fds'].append({temp_field.card_name: data})
        return render(request, 'testing_1.html', context)

    return render(request, 'layout.html',context)
       


@login_required(login_url='/login/')
def Vibflow(request):
    return render(request, 'Dashboard/vibflow.html')


@login_required(login_url='/login/')
def Overflow(request):
    return render(request, 'Dashboard/overload.html')


def fast_chart(request):
    return render(request, 'index-chart.html')


def booth_alldata(request):
    return render(request, 'booth_alldata.html')


def oven_alldata(request):
    return render(request, 'oven_data.html')


def temp_alldata(request):
    return render(request, 'detail_temp.html')


def chart_testing(request):
    return render(request, 'chart_testing.html')


def getChartData(tag_list, startdate, enddate):
    context = {}
    row2_time = []
    row2_data = []

    if startdate == None or enddate == None:
        last_7_days = datetime.now()-timedelta(days=1)
        # last_7_days = last_7_days.strftime("%y-%m-%d_%H:%M:%S")
        for i in tag_list:
            row2_data.append({"name": i, "type": "line", "data": [j.value for j in list(
                EquipmentDataLog.objects.filter(tag_address__tag_address=i, logged_at_date__gte=last_7_days).order_by('-id'))]})
        row2_time = [t.logged_at_date for t in list(EquipmentDataLog.objects.filter(
            tag_address__tag_address=i, logged_at_date__gte=last_7_days).order_by("id").order_by('-id'))]

    else:
        for i in tag_list:
            row2_data.append({"name": i, "type": "line", "data": [j.value for j in list(EquipmentDataLog.objects.filter(
                tag_address__tag_address=i, logged_at_date__gte=startdate, logged_at_date__lte=enddate).order_by("id"))]})
        row2_time = [t.logged_at_date for t in list(EquipmentDataLog.objects.filter(
            tag_address__tag_address=i, logged_at_date__gte=startdate, logged_at_date__lte=enddate).order_by("id"))]

    response = {"data": row2_data,
                "legends": tag_list,
                "time": row2_time}
    return JsonResponse(response, safe=False)


def getChartData_resp(tag_list, startdate=None, enddate=None):
    context = {}
    row2 = []
    # if tag_list != ['']:
    if startdate == None or enddate == None:
        last_2_days = datetime.now()-timedelta(days=2)
        print("mohit")
        last_2_days = last_2_days.strftime("%y-%m-%d_%H:%M:%S")
        row2_data = []
        for i in tag_list:
            i = i.split(',')
            for j in i:
                row2_data.append({"name": j, "type": "line", "data": [k.value for k in list(
                    EquipmentDataLog.objects.filter(tag_address__tag_address=j, logged_at__gte=last_2_days).prefetch_related('tag_address').values('value').order_by('-id')[:1200])]})
            row2_time = [t.logged_at for t in list(EquipmentDataLog.objects.filter(
                tag_address__tag_address=i, logged_at__gte=last_2_days).prefetch_related('tag_address').values('logged_at').order_by('-id')[:1200])]
            
    else:
        for i in tag_list:
            row2_data.append({"name": i, "type": "line", "data": [j.value for j in list(EquipmentDataLog.objects.filter(
                tag_address__tag_address=i, logged_at__gte=startdate, logged_at__lte=enddate).order_by('-id').prefetch_related('tag_address').values('value')[:1200])]})
        row2_time = [t.logged_at for t in list(EquipmentDataLog.objects.filter(
            tag_address__tag_address=i, logged_at__gte=startdate, logged_at__lte=enddate).prefetch_related('tag_address').values('logged_at').order_by('-id')[:1200])]

    response = {"data": row2_data,
                "legends": tag_list,
                "time": row2_time}
    # response = True            
    return response


@login_required(login_url='/login/')
def add_project_name(request):
    context = {}
    context['project_names'] = ProjectName.objects.all()
    if request.FILES:
        template = 'Dashboard/add_project_name.html'
        if request.method == 'GET':
            return render(request, template, context)
        myfile = request.FILES['files']
        data_set = myfile.read().decode('UTF-8')
        io_string = io.StringIO(data_set)
        next(io_string)
        for column in csv.reader(io_string, delimiter=',', quotechar="|"):
            proj = ProjectName.objects.filter(project_name=column[0])
            if proj:
                context['message'] = "SOME PROJECT IS ALREADY EXIST"+"  "
                return render(request, 'Dashboard/add_project_name.html', context)

            else:
                created = ProjectName.objects.update_or_create(
                    project_name=column[0],
                    tm_no=column[1],


                )
                context["message"] = "CSV UPLOAD SUCCESSFULLY"

        return render(request, 'Dashboard/add_project_name.html', context)
    elif request.method == 'POST':

        project_name = request.POST.get('project_name')
        tm_no = request.POST.get('tm_no')
        proj = ProjectName.objects.filter(project_name=project_name)

        if proj:
            # print(project_name)
            context['message'] = "Project  is already Exits..!!"
            return render(request, 'Dashboard/add_project_name.html', context)
        else:
            ProjectName.objects.create(project_name=project_name, tm_no=tm_no)
            context["message"] = "PROJECT ADDED SUCESSFULLY..!!"

    return render(request, 'Dashboard/add_project_name.html', context)


@login_required(login_url='/login/')
def add_facility_name(request):
    context = {}
    context['facility_names'] = FacilityName.objects.all()
    context['project_names'] = ProjectName.objects.all()

    if request.FILES:
        template = 'Dashboard/add_facility_name.html'
        if request.method == 'GET':
            return render(request, template, context)
        myfile = request.FILES['files']
        data_set = myfile.read().decode('UTF-8')
        io_string = io.StringIO(data_set)
        next(io_string)
        for column in csv.reader(io_string, delimiter=',', quotechar="|"):
            fac = FacilityName.objects.filter(
                facility_name=column[1], project_name__project_name=column[0])
            if fac:
                context['message'] = "SOME FACILITY IN CSV ALREADY EXIST IN THIS PROJECT"+"  "+column[0]
                return render(request, 'Dashboard/add_facility_name.html', context)

            else:
                created = FacilityName.objects.update_or_create(
                    project_name=ProjectName.objects.get(id=column[3]),
                    facility_name=column[0],
                    ip_address=column[1],
                    remote_network=column[2],

                )
                context["message"] = "CSV UPLOAD SUCCESSFULLY..!!"

        return render(request, 'Dashboard/add_facility_name.html', context)
    elif request.method == 'POST':
        project_name = request.POST.get('project_name')
        facility_name = request.POST.get('facility_name')
        ip_address = request.POST.get('ip_address')
        remote_network = request.POST.get('remote_network')

        fac = FacilityName.objects.filter(
            facility_name=facility_name, project_name__project_name=project_name)

        if fac:

            context['message'] = "THIS FACILITY NAME IS ALREADY EXIST IN THIS PROJECT" + \
                "  "+project_name
            return render(request, 'Dashboard/add_facility_name.html', context)
        else:
            FacilityName.objects.create(
                project_name=ProjectName.objects.get(project_name=project_name), facility_name=facility_name, ip_address=ip_address, remote_network=remote_network)
            context["message"] = "FACILITY ADDED SUCESSFULLY"

    return render(request, 'Dashboard/add_facility_name.html', context)

@login_required(login_url='/login/')
def add_tags_name(request):
    context = {}
    context['tag_names'] = EquipTagsList.objects.all()
    context['facility_names'] = FacilityName.objects.all()
    context['project_names'] = ProjectName.objects.all()
    context['equip_id'] = EquipmentList.objects.all()
    if request.FILES:
        template = 'Dashboard/add_tag_name.html'
        if request.method == 'GET':
            return render(request, template, context)
        myfile = request.FILES['files']
        data_set = myfile.read().decode('UTF-8')
        io_string = io.StringIO(data_set)
        next(io_string)
        for column in csv.reader(io_string, delimiter=',', quotechar="|"):
            tag = EquipTagsList.objects.filter(
                tag_address=column[2], facility_name__facility_name=column[1], project_name__project_name=column[0])
            if tag:
                context['message'] = "SOME TAGS IN CSV ALREADY EXIST IN THIS PROJECT"+"  "+column[0]
                return render(request, 'Dashboard/add_tag_name.html', context)

            else:
                created = EquipTagsList.objects.update_or_create(
                    project_name=ProjectName.objects.get(
                        project_name=column[5]),
                    facility_name=FacilityName.objects.get(
                        facility_name=column[4], project_name__project_name=column[5]),
                    tag_address=column[0],
                    tag_description=column[1],
                    data_type=column[2],
                    status_type=column[7],
                    equip_id=EquipmentList.objects.get(equip_id=column[3]),
                    status=column[6],
                    start_stop=column[9],
                    control_type=column[8],
                )
                context["message"] = "CSV UPLOAD SUCCESSFULLY"

        return render(request, 'Dashboard/add_tag_name.html', context)

    elif request.method == "POST":
        project_name = request.POST.get('project_name')
        facility_name = request.POST.get('facility_name')
        tag_address = request.POST.get('tag_address')
        tag_description = request.POST.get('tag_description')
        data_type = request.POST.get('data_type')
        status_type = request.POST.get('status_type')
        equip_id = request.POST.get('equid_id')
        status = request.POST.get('status')
        start_stop = request.POST.get('start_stop')
        control_type = request.POST.get('control_type')
       
        tag = EquipTagsList.objects.filter(
            tag_address=tag_address, facility_name__facility_name=facility_name, project_name__project_name=project_name)

        if tag:
            context['message'] = "THIS TAG IS ALREADY EXIST IN THIS PROJECT" + \
                "  "+project_name
            return render(request, 'Dashboard/add_tag_name.html', context)
        else:
            EquipTagsList.objects.create(
                project_name=ProjectName.objects.get(project_name=project_name), facility_name=FacilityName.objects.get(facility_name=facility_name, project_name__project_name=project_name),
                tag_address=tag_address,
                tag_description=tag_description,
                data_type=data_type,
                status_type=status_type,
                equip_id=EquipmentList.objects.get(equip_id=equip_id),
                status=status,
                start_stop=start_stop,
                control_type=control_type)
            context["message"] = "TAG ADDED SUCCESSFULLY"

    return render(request, 'Dashboard/add_tag_name.html', context)

@login_required(login_url='/login/')
def add_equip_list(request):
    context = {}
    context['facility_names'] = FacilityName.objects.all()
    context['project_names'] = ProjectName.objects.all()
    context['equip_id'] = EquipmentList.objects.all()
    if request.FILES:
        template = 'Dashboard/add_equip_list.html'
        if request.method == 'GET':
            return render(request, template, context)
        myfile = request.FILES['files']
        data_set = myfile.read().decode('UTF-8')
        io_string = io.StringIO(data_set)
        next(io_string)
        
        for column in csv.reader(io_string, delimiter=',', quotechar="|"):
            
            
            equip = EquipmentList.objects.filter(equip_id=column[0],facility__facility_name=column[22]
                     )
            if equip:
                context['message'] = "SOME EQUIP_ID IN CSV ALREADY EXIST IN THIS FACILITY"+"  "+column[22]
                return render(request, 'Dashboard/add_equip_list.html', context)

            else:
                created = EquipmentList.objects.update_or_create(
                    equip_id =column[0],
                    equip_name=column[1],
                    facility=FacilityName.objects.get(
                        facility_name=column[22]),
                    zone_of_facility=column[3],
                    equip_type=column[4],
                    active=column[5],
                    qr_image=column[6],
                    qr_image_cdn=column[7],
                    image=column[8],
                    image_cdn=column[9],
                    des=column[10],
                    spec=column[11],
                    acc=column[12],
                    model=column[13],
                    manf=column[14],
                    agent=column[15],
                    made_in=column[16],
                    width=column[17],
                    height=column[18],
                    length=column[19],
                    volume=column[20],
                    # created=column[21],
                    analysis=column[23],
                )
                context["message"] = "CSV UPLOAD SUCCESSFULLY"

        return render(request, 'Dashboard/add_equip_list.html', context)

    elif request.method == "POST":
        equip_id =request.POST.get('equip_id')
        equip_name=request.POST.get('equip_name')
        facility=request.POST.get('facility')
        zone_of_facility=request.POST.get('zone_of_facility')
        equip_type=request.POST.get('equip_type')
        active=request.POST.get('active')
        qr_image=request.POST.get('qr_image')
        qr_image_cdn=request.POST.get('qr_image_cdn')
        image=request.POST.get('image')
        image_cdn=request.POST.get('image_cdn')
        des=request.POST.get('des')
        spec=request.POST.get('spec')
        acc=request.POST.get('acc')
        model=request.POST.get('model')
        manf=request.POST.get('manf')
        agent=request.POST.get('agent')
        made_in=request.POST.get('made_in')
        width=request.POST.get('width')
        height=request.POST.get('height')
        length=request.POST.get('length')
        volume=request.POST.get('volume')
        created=request.POST.get('created')
        analysis=request.POST.get('analysis')
        equip = EquipmentList.objects.filter(equip_id=equip_id,
                     facility__facility_name=facility)



        if equip:
            context['message'] = "THIS EQUIP_ID IS ALREADY EXIST IN THIS FACILITY" + \
                "  "+facility
            return render(request, 'Dashboard/add_equip_list.html', context)
        else:
             EquipmentList.objects.update_or_create(
                    equip_id =  equip_id,
                    equip_name= equip_name,
                    
                    facility=FacilityName.objects.get(
                        facility_name=facility),
                    zone_of_facility=zone_of_facility,
                    equip_type=equip_type,
                    active=active,
                    qr_image=   qr_image,
                    qr_image_cdn=qr_image_cdn,
                    image=      image,
                    image_cdn= image_cdn,
                    des= des,
                    spec= spec,
                    acc= acc,
                    model= model,
                    manf= manf,
                    agent= agent,
                    made_in= made_in,
                    width= width,
                    height= height,
                    length= length,
                    volume= volume,
                    created= created,
                    analysis= analysis,
                )
             context["message"] = "EQUIP LIST ADDED SUCCESSFULLY"

    return render(request, 'Dashboard/add_equip_list.html', context)

def handler404(request):
    return render(request, '400.html', status=404)


def handler500(request):
    return render(request, '500.html', status=500)


def Overview(request,project_name,facility_name):
    context = {}
    if request.method == "POST":
        post=request.POST
        print(request.POST)
        project=ProjectName.objects.get(project_name=request.POST.get('project_name'))
        print(project)
        facility=FacilityName.objects.get(facility_name=request.POST.get('facility_name'))
        print(facility)
        key_list = list(post.keys())    
        print(len(key_list))
        if ProjectFacProcessFlow.objects.filter(project_name__project_name=project,facility_name__facility_name=facility):
            print("iffff")
            project=ProjectFacProcessFlow.objects.get(project_name__project_name=project,facility_name__facility_name=facility)
            serializer = ProjectFacProcessFlowSerializer(project)
            
            return JsonResponse(serializer.data, safe=False)
         
        elif  len(key_list) == 3 :
            print("FILES")
            process=ProjectFacProcessFlow()
            process.project_name=ProjectName.objects.get(project_name=project)
            process.facility_name=FacilityName.objects.get(facility_name=facility)
            process.svg_html=request.POST.get('svg')
            process.save()    


        else:
            print("elseee")
            message="No SVG"
            return JsonResponse(message, safe=False) 
    

        # print("OKKKKKK")
    return render(request,'Dashboard/overview.html', context) 


