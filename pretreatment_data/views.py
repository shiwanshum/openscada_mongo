from django.shortcuts import render, HttpResponse
from pretreatment_data.models import pus_111
# from PlantMimics.models import  PlantEquipments
from django.http import JsonResponse
from django.contrib.auth import get_user_model
from django.core import serializers
from django.db.models import Avg
import json
from django.contrib.auth.decorators import login_required
from PlantMimics.models import Spececdata
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Q
# from openpyxl import load_workbook
import datetime
import requests

# Create your views here.
User = pus_111()
@csrf_exempt
@login_required(login_url='/login/')
def live_data(request):
    context = {}
    # data = requests.get('https://192.160.1.245:39320/iotgateway/read/?ids=TSS.TSS.Temperature.PUS_111', verify=False)
    # print(data)
    # objects =(json.loads(data.text))
    # print(objects['readResults'])
    # for object in objects['readResults']:
    #     print(object['v'])

    # if request.is_ajax():
    #
    #
    #     pythoncom.CoInitialize()
    #     client = win32com.client.Dispatch('OpcLabs.EasyOpc.DataAccess.EasyDAClient')
    #     pus_111 = client.ReadItemValue('', 'Kepware.KEPServerEX.V6', '_System._Time_Second')
    #     test = "Zone2"
    #     c = {'pus_111': pus_111 , "test": test}
    #     return JsonResponse(c)
    # else:
    #
    #     return render(request, "PlantMimics/PT_Over.html"  )

    return render(request, "PlantMimics/PT_Over.html"  )

def get_data(request, equip_slug):
    # query = PlantEquipmentData.objects.filter(equip_id__slug=equip_slug)
    dump = serializers.serialize('json', query)
    temperature = [d["fields"]['temperature'] for d in json.loads(dump)]
    frequency = [d["fields"]['frequency'] for d in json.loads(dump)]
    current = [d["fields"]['current'] for d in json.loads(dump)]
    vibration = [d["fields"]['vibration'] for d in json.loads(dump)]
    date = [d["fields"]['date'] for d in json.loads(dump)]
    averages =query.aggregate(avg_temp = Avg('temperature'),avg_freq=Avg('frequency'),avg_vib =Avg('vibration'),avg_curr =Avg('current') )
    # print (averages)
    qs_data= temperature
    qs_labels= date
    output_data = {
        "temperature": temperature,
        "date": date,
        "vibration": vibration,
        "frequency": frequency,
        "current": current,
        "avgtemp": round(averages['avg_temp'],2),
        "avgfreq": round(averages['avg_freq'],2),
        "avgvib":  round(averages['avg_vib'],2),
        "avgcurr": round(averages['avg_curr'],2),
    }
    # print(output_data)
    return JsonResponse(output_data)

#
@csrf_exempt
def zone_spec_data(request, *args, **kwargs):
    dump=''
    # if request.method == "POST":
    zone =  request.GET.get('zone' or None)
    if zone == "Zone1":
        print("Zone1")
    #     dump = serializers.serialize('json',Spececdata.objects.filter(equip_fac='PPE' , equip_code='111'))
    #     dumpjson = [d["fields"]for d in json.loads(dump)]
    #
    #     fac = [d["fields"]["equip_fac"]for d in json.loads(dump)]
    #     equip = [d["fields"]["equip_equip"]for d in json.loads(dump)]
    #     code = [d["fields"]["equip_code"]for d in json.loads(dump)]
    #     des = [d["fields"]["equip_des"]for d in json.loads(dump)]
        dump = Spececdata.objects.filter(Q(equip_fac='PPE' ), Q(equip_code='111') | Q(equip_code='121'))
        print(dump)
        data = []
        for a in dump:
            data.append({"fac":a.equip_fac,
                         "equip":a.equip_equip,
                         "code":a.equip_code,
                         "des":a.equip_des,
                         "spec":a.equip_spec,
                         "model":a.equip_model,
                         })
        print(data)
        return JsonResponse(data , safe=False)

    elif zone == "Zone2":
        dump = Spececdata.objects.filter(Q(equip_fac='PPE' ), Q(equip_code='211') | Q(equip_code='212') | Q(equip_code='221'))
        data = []
        for a in dump:
            data.append({"fac":a.equip_fac,
                         "equip":a.equip_equip,
                         "code":a.equip_code,
                         "des":a.equip_des,
                         "spec":a.equip_spec,
                         "model":a.equip_model,
                         })

        return JsonResponse(data, safe=False)

    elif zone == "Zone3":
        dump = Spececdata.objects.filter(Q(equip_fac='PPE' ), Q(equip_code='311') | Q(equip_code='321') | Q(equip_code='331'))
        data = []
        for a in dump:
            data.append({"fac":a.equip_fac,
                         "equip":a.equip_equip,
                         "code":a.equip_code,
                         "des":a.equip_des,
                         "spec":a.equip_spec,
                         "model":a.equip_model,
                         })

        return JsonResponse(data, safe=False)
    elif zone == "Zone4":
        dump = Spececdata.objects.filter(Q(equip_fac='PPE' ), Q(equip_code='411') | Q(equip_code='471') | Q(equip_code='472'))
        data = []
        for a in dump:
            data.append({"fac":a.equip_fac,
                         "equip":a.equip_equip,
                         "code":a.equip_code,
                         "des":a.equip_des,
                         "spec":a.equip_spec,
                         "model":a.equip_model,
                         })

        return JsonResponse(data, safe=False)
    elif zone == "Zone5":
        dump = Spececdata.objects.filter(Q(equip_fac='PPE' ), Q(equip_code='511') | Q(equip_code='512') | Q(equip_code='521'))
        data = []
        for a in dump:
            data.append({"fac":a.equip_fac,
                         "equip":a.equip_equip,
                         "code":a.equip_code,
                         "des":a.equip_des,
                         "spec":a.equip_spec,
                         "model":a.equip_model,
                         })

        return JsonResponse(data, safe=False)
    elif zone == "Zone6":
        dump = Spececdata.objects.filter(Q(equip_fac='PPE' ), Q(equip_code='611') | Q(equip_code='621') | Q(equip_code='631'))
        data = []
        for a in dump:
            data.append({"fac":a.equip_fac,
                         "equip":a.equip_equip,
                         "code":a.equip_code,
                         "des":a.equip_des,
                         "spec":a.equip_spec,
                         "model":a.equip_model,
                         })

        return JsonResponse(data, safe=False)
    elif zone == "Zone7":
        dump = Spececdata.objects.filter(Q(equip_fac='PPE' ), Q(equip_code='711'))
        data = []
        for a in dump:
            data.append({"fac":a.equip_fac,
                         "equip":a.equip_equip,
                         "code":a.equip_code,
                         "des":a.equip_des,
                         "spec":a.equip_spec,
                         "model":a.equip_model,
                         })

        return JsonResponse(data, safe=False)

@csrf_exempt

def sparepartlist(request):
    if request.method == "POST":
        facility = request.POST.get('facility')
        equip = request.POST.get('equip')
        code = request.POST.get('code')
        des = request.POST.get('des')
        model = request.POST.get('model')
        wb = load_workbook('doc.xlsx', keep_vba=True)
        ws = wb.active
        date = datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        time = datetime.datetime.now().time().strftime('%H:%M:%S')
        ws['B3'] = date
        ws['B14'] = facility
        ws['C14'] = equip
        ws['D14'] = code
        ws['E14'] = des
        ws['F14'] = model
        wb.template = False
        wb.save(str(date) + '.xlsm')

    return render(request, "spec_data/raise.html"  )



@login_required(login_url='/login/')
def pus_111_data(request, equip_slug):
    context = {}
    # context['plant_equip_info'] = PlantEquipments.objects.get(slug=equip_slug)
    context['notification'] = Equipment_maintenance_history.objects.filter(last_maintained_field__equip_id__slug = equip_slug).order_by("created")
    # print(context['notification'])
    if request.is_ajax():
        equip_curr = requests.get('https://192.162.2.122:39320/iotgateway/read/?ids=TSS.TSS1.AsuTrend.D346', verify=False)
        object1 =(json.loads(equip_curr.text))
        # return HttpResponse(json.dumps(object1['readResults'][0]['v']))



        equip_freq = requests.get('https://192.162.2.122:39320/iotgateway/read/?ids=TSS.TSS1.AsuTrend.D342', verify=False)
        object2 =(json.loads(equip_freq.text))
        # return HttpResponse(json.dumps(object2['readResults'][0]['v']))


        equip_temp = requests.get('https://192.162.2.122:39320/iotgateway/read/?ids=TSS.TSS1.AsuTrend.D354', verify=False)
        object3 =(json.loads(equip_temp.text))
        # return HttpResponse(json.dumps(object3['readResults'][0]['v']))

        equip_vib = requests.get('https://192.162.2.122:39320/iotgateway/read/?ids=TSS.TSS1.AsuTrend.D350', verify=False)
        object4 =(json.loads(equip_vib.text))
        return JsonResponse({
                "data1":json.dumps(round(object1['readResults'][0]['v'], 2)),
                "data2":json.dumps(round(object2['readResults'][0]['v'], 2)),
                "data3":json.dumps(round(object3['readResults'][0]['v'], 2)),
                "data4":json.dumps(round(object4['readResults'][0]['v'], 2))
                })



    # context['equip_data'] = PlantEquipmentData.objects.get(equip_id__slug=equip_slug)
    return render(request,'Dashboard/pus111.html',context)

@login_required(login_url='/login/')
def pus_data(request, equip_slug):
    context = {}
    context['slug'] = equip_slug
    # context['equip_data'] = PlantEquipmentData.objects.filter(equip_id__slug=equip_slug)
    return render(request,'Dashboard/tables.html',context)

@login_required(login_url='/login/')
def pus_data_maintenance(request, equip_slug):
    context = {}
    context['maintenance_histories'] = Equipment_maintenance_history.objects.filter(last_maintained_field__equip_id__slug=equip_slug)
    # equip = PlantEquipments.objects.get(slug=equip_slug)
    if request.method == "POST":
        scheduled = ''.join(request.POST.getlist('checks'))
        # print(scheduled)
        schedule = Equipment_maintenance_schedule()
        # vervg.scheduled = True
        setattr(schedule, scheduled, True)
        schedule.equip_id = equip
        schedule.activity = request.POST.get('activity')
        if 'daily' in request.POST:
            schedule.daily =request.POST.get('daily')
        if 'weekly' in request.POST:
            schedule.weekly =request.POST.get('weekly')
        if 'monthly' in request.POST:
            schedule.monthly =request.POST.get('monthly')
        if 'yearly' in request.POST:
            schedule.yearly =request.POST.get('yearly')
        schedule.user = request.user

        schedule.save()
        # print(vervg.scheduled)
        history = Equipment_maintenance_history()
        history.last_maintained_field = schedule
        history.created = datetime.datetime.now()
        history.save()
        # print(request.POST.getlist('checks[]'))
    return render(request,'Dashboard/maintenance.html',context)

from qr.models import EquipmentMaintenance

@login_required(login_url='/login/')
def equip_maint(request, equip_slug):
    context={}
    context['maintenance'] = EquipmentMaintenance.objects.filter(equip_id__slug=equip_slug)
    return render(request,'scada/activity_filter.html',context)
