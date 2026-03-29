from django.shortcuts import render,HttpResponse
# import win32com.client
# import pythoncom
import json
from django.http import JsonResponse
import sqlite3
from PlantMimics.serializers import PlantMimicsSerializer
from PlantMimics.models import Log, Plantfacility
from django.contrib.auth.decorators import login_required
# from Configuration.models import Tag
import requests
import urllib3
# from pretreatment_data.models import pus_111
from PlantMimics.models import  PlantEquipmentData, PlantEquipments



urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


# Create your views here.
@login_required(login_url='/login/')
def PlantOverview(request):
    if request.is_ajax():
        try:
            TDH_ID = requests.get('https://192.162.2.122:39320/iotgateway/read/?ids=TSS.TSS1.AsuTrend.D354', verify=False)
            TDH_response =(json.loads(TDH_ID.text))
            TDH =  round(TDH_response['readResults'][0]['v'],2)
            opc_dict = {'insert_opc': TDH}

            return HttpResponse(json.dumps(TDH), content_type='application/json')

        except:
            pass    

    else:
        return render(request,'PlantMimics/PlantOverview.html')




@login_required(login_url='/login/')
def PTZone1(request):
    if request.is_ajax():
        try:
            TDH_ID = requests.get('https://192.162.2.122:39320/iotgateway/read/?ids=TSS.TSS1.AsuTrend.D354', verify=False)
            TDH_response =(json.loads(TDH_ID.text))
            TDH =  round(TDH_response['readResults'][0]['v'],2)
            opc_dict = {'insert_opc': TDH}
        # return HttpResponse(json.dumps(name), content_type='application/json')

            return HttpResponse(json.dumps(TDH), content_type='application/json')

        except:
            pass    

    else:
        return render(request,'PlantMimics/PT_Zone_1.html')
@login_required(login_url='/login/')
def OvenOverview(request):
    if request.is_ajax():
        try:
            TDH_ID = requests.get('https://192.162.2.122:39320/iotgateway/read/?ids=TSS.TSS1.AsuTrend.D354', verify=False)
            TDH_response =(json.loads(TDH_ID.text))
            TDH =  round(TDH_response['readResults'][0]['v'],2)
            opc_dict = {'insert_opc': TDH}

            return HttpResponse(json.dumps(TDH), content_type='application/json')

        except:
            pass    

    else:
        return render(request,'PlantMimics/Oven_Over.html')


@login_required(login_url='/login/')
def ASUOverview(request):
    if request.is_ajax():
        server_addr = Tag.objects.get(id=1)
        try:
        # for ip in server_addr:
            add = server_addr.server
            BBU_101_ERR_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.BBU_101_ERR', verify=False)
            BBU_101_ERR_response =(json.loads(BBU_101_ERR_ID.text))
            BBU_101_ERR =  BBU_101_ERR_response['readResults'][0]['v']
            # print(BBU_101_ERR)

            BBU_101_RUN_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.BBU_101_RUN', verify=False)
            BBU_101_RUN_response =(json.loads(BBU_101_RUN_ID.text))
            BBU_101_RUN =  BBU_101_RUN_response['readResults'][0]['v']
            # print(BBU_101_RUN)

            BBU_PRS_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.BBU_PRS', verify=False)
            BBU_PRS_response =(json.loads(BBU_PRS_ID.text))
            BBU_PRS =  BBU_PRS_response['readResults'][0]['v']

            BCM_101_ERR_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.BCM_101_ERR', verify=False)
            BCM_101_ERR_response =(json.loads(BCM_101_ERR_ID.text))
            BCM_101_ERR =  BCM_101_ERR_response['readResults'][0]['v']

            BCM_101_OK_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.BCM_101_OK', verify=False)
            BCM_101_OK_response =(json.loads(BCM_101_OK_ID.text))
            BCM_101_OK =  BCM_101_OK_response['readResults'][0]['v']

            BCV_101_ERR_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.BCV_101_ERR', verify=False)
            BCV_101_ERR_response =(json.loads(BCV_101_ERR_ID.text))
            BCV_101_ERR =  BCV_101_ERR_response['readResults'][0]['v']

            BCV_101_OK_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.BCV_101_OK', verify=False)
            BCV_101_OK_response =(json.loads(BCV_101_OK_ID.text))
            BCV_101_OK =  BCV_101_OK_response['readResults'][0]['v']

            BGL_111_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.BGL_111', verify=False)
            BGL_111_response =(json.loads(BGL_111_ID.text))
            BGL_111 =  BGL_111_response['readResults'][0]['v']

            BMV_101_ERR_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.BMV_101_ERR', verify=False)
            BMV_101_ERR_response =(json.loads(BMV_101_ERR_ID.text))
            BMV_101_ERR =  BMV_101_ERR_response['readResults'][0]['v']

            BMV_101_OK_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.BMV_101_OK', verify=False)
            BMV_101_OK_response =(json.loads(BMV_101_OK_ID.text))
            BMV_101_OK =  BMV_101_OK_response['readResults'][0]['v']

            BPH_101_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.BPH_101', verify=False)
            BPH_101_response =(json.loads(BPH_101_ID.text))
            BPH_101 =  BPH_101_response['readResults'][0]['v']

            BPL_101_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.BPL_101', verify=False)
            BPL_101_response =(json.loads(BPL_101_ID.text))
            BPL_101 =  BPL_101_response['readResults'][0]['v']

            BPV_101_RUN_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.BPV_101_RUN', verify=False)
            BPV_101_RUN_response =(json.loads(BPV_101_RUN_ID.text))
            BPV_101_RUN =  BPV_101_RUN_response['readResults'][0]['v']

            BVV_101_OK_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.BVV_101_OK', verify=False)
            BVV_101_OK_response =(json.loads(BVV_101_OK_ID.text))
            BVV_101_OK =  BVV_101_OK_response['readResults'][0]['v']

            DAA_ERR_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.DAA_ERR', verify=False)
            DAA_ERR_response =(json.loads(DAA_ERR_ID.text))
            DAA_ERR =  DAA_ERR_response['readResults'][0]['v']

            DAA_OPEN_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.DAA_OPEN', verify=False)
            DAA_OPEN_response =(json.loads(DAA_OPEN_ID.text))
            DAA_OPEN =  DAA_OPEN_response['readResults'][0]['v']

            FAS_101_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.FAS_101', verify=False)
            FAS_101_response =(json.loads(FAS_101_ID.text))
            FAS_101 =  FAS_101_response['readResults'][0]['v']

            FAS_PRS_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.FAS_PRS', verify=False)
            FAS_PRS_response =(json.loads(FAS_PRS_ID.text))
            FAS_PRS =  FAS_PRS_response['readResults'][0]['v']

            FLAME_ERR_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.FLAME_ERR', verify=False)
            FLAME_ERR_response =(json.loads(FLAME_ERR_ID.text))
            FLAME_ERR =  FLAME_ERR_response['readResults'][0]['v']

            FLAME_ON_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.FLAME_ON', verify=False)
            FLAME_ON_response =(json.loads(FLAME_ON_ID.text))
            FLAME_ON =  FLAME_ON_response['readResults'][0]['v']

            GLC_111_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.GLC_111', verify=False)
            GLC_111_response =(json.loads(GLC_111_ID.text))
            GLC_111 =  GLC_111_response['readResults'][0]['v']

            HIGH_LEVEL_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.HIGH_LEVEL', verify=False)
            HIGH_LEVEL_response =(json.loads(HIGH_LEVEL_ID.text))
            HIGH_LEVEL =  HIGH_LEVEL_response['readResults'][0]['v']

            IT_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.IT', verify=False)
            IT_response =(json.loads(IT_ID.text))
            IT =  IT_response['readResults'][0]['v']

            LOW_LEVEL_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.LOW_LEVEL', verify=False)
            LOW_LEVEL_response =(json.loads(LOW_LEVEL_ID.text))
            LOW_LEVEL =  LOW_LEVEL_response['readResults'][0]['v']

            PUS_101_ERR_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.PUS_101_ERR', verify=False)
            PUS_101_ERR_response =(json.loads(PUS_101_ERR_ID.text))
            PUS_101_ERR =  PUS_101_ERR_response['readResults'][0]['v']

            PUS_101_RUN_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.PUS_101_RUN', verify=False)
            PUS_101_RUN_response =(json.loads(PUS_101_RUN_ID.text))
            PUS_101_RUN =  PUS_101_RUN_response['readResults'][0]['v']

            SPRAY_ON_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.SPRAY_ON', verify=False)
            SPRAY_ON_response =(json.loads(SPRAY_ON_ID.text))
            SPRAY_ON =  SPRAY_ON_response['readResults'][0]['v']

            SVW_251_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.SVW_251', verify=False)
            SVW_251_response =(json.loads(SVW_251_ID.text))
            SVW_251 =  SVW_251_response['readResults'][0]['v']

            UV_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.ASU.UV', verify=False)
            UV_response =(json.loads(UV_ID.text))
            UV =  UV_response['readResults'][0]['v']

            TDH_ID = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.AsuTrend.D354', verify=False)
            TDH_response =(json.loads(TDH_ID.text))
            TDH =  round(TDH_response['readResults'][0]['v'],2)

            opc_dict = {'BBU_101_ERR': BBU_101_ERR,
                        'BBU_101_RUN': BBU_101_RUN,
                        'BBU_PRS': BBU_PRS,
                        'BCM_101_ERR': BCM_101_ERR,
                        'BCM_101_OK': BCM_101_OK,
                        'BCV_101_ERR': BCV_101_ERR,
                        'BCV_101_OK': BCV_101_OK,
                        'BGL_111': BGL_111,
                        'BMV_101_ERR': BMV_101_ERR,
                        'BMV_101_OK': BMV_101_OK,
                        'BPH_101': BPH_101,
                        'BPL_101': BPL_101,
                        'BPV_101_RUN': BPV_101_RUN,
                        'BVV_101_OK': BVV_101_OK,
                        'DAA_ERR': DAA_ERR,
                        'DAA_OPEN': DAA_OPEN,
                        'FAS_101': FAS_101,
                        'FAS_PRS': FAS_PRS,
                        'FLAME_ERR': FLAME_ERR,
                        'FLAME_ON': FLAME_ON,
                        'GLC_111': GLC_111,
                        'HIGH_LEVEL': HIGH_LEVEL,
                        'IT': IT,
                        'LOW_LEVEL': LOW_LEVEL,
                        'PUS_101_ERR': PUS_101_ERR,
                        'PUS_101_RUN': PUS_101_RUN,
                        'SPRAY_ON': SPRAY_ON,
                        'SVW_251': SVW_251,
                        'UV': UV,
                        'TDH': TDH,
                                   }


            return JsonResponse(opc_dict)
        except:
            pass    

    return render(request,'PlantMimics/ASU_Over.html')


@login_required(login_url='/login/')
def BOOTHOverview(request):
    context = {}
    return render(request,'PlantMimics/Boothoverview.html')


# @login_required(login_url='/login/')


