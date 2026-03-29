from rest_framework.views import APIView
from rest_framework.response import Response
# from Configuration.models import Tag
from Dashboard.models import TemplateName, TemplateFields
from data_logs.models import EquipmentDataLog
from accounts.models import UserProfile
from configuration.models import KepwareModel, EquipTagsList
import requests, json, urllib3, datetime, timeit
from django.core.exceptions import ObjectDoesNotExist
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

#server_addr = Tag.objects.get(id=1)
#add = server_addr.server
# today = datetime.datetime.now().date()
# class Index_Sensors_Data(APIView):
#     def get(self, request, i_o, fac_name, format=None):
#         data = ""
#         return Response(data)
        # try:
        #     pass
        #     # booth_in_temp_id = requests.get('https://'+add+':39320/iotgateway/read/?ids=TSS.TSS1.'+fac_name+'.'+i_o, verify=False)
        #     # response =(json.loads(booth_in_temp_id.text))
        #     # data =  round((response['readResults'][0]['v']),2)
        #     # return Response(data)
        # except:
        #     data = ""
        #     return Response(data)
TEST =False
class GraphData(APIView):

        def get(self, request, pk, format=None,  *args, **kwargs):
                temp_field = TemplateFields.objects.get(id=pk)
                row2_data = []
                row2_time = []
                g_data = []
                legends = []
                data = []
                datetime_aar = []
                # for temp_field in temp_fields:
                CL_BOOTH =['CL_AIR_SUPPLY_UNIT', 'CL_SLUDGER']
                TCL_BOOTH = ['TCL_AIR_SUPPLY_UNIT', 'TCL_SLUDGER']
                # print(temp_field.id)
                # tag_list = [temp_field.card_ids]
                # timestamp = datetime.datetime.now().strftime('%y-%m-%d_%H:%M:%S')
                # datestamp = datetime.datetime.now()
                # start_time = timeit.default_timer()
                for card_id in [temp_field.card_ids]:
                        if ',' in card_id:
                                card_ids = card_id.split(',')
                                for j , new_card_id in enumerate(card_ids):
                                        try:
                                                equip = EquipTagsList.objects.get(tag_address=new_card_id)
                                                if equip.facility_name.facility_name in CL_BOOTH:
                                                        fac = 'CL_BOOTH'
                                                elif equip.facility_name.facility_name in TCL_BOOTH: 
                                                        fac = 'TCL_BOOTH'
                                                else:
                                                        fac =  equip.facility_name.facility_name    
                                                if j == 0:
                                                
                                                        url = "ids=TIPS."+fac+".TAG_DATA."+new_card_id
                                                else:
                                                        url += "&ids=TIPS."+fac+".TAG_DATA."+new_card_id

                                        except ObjectDoesNotExist:
                        
                                                url = ""
                        else:
                                try:
                                        equip = EquipTagsList.objects.get(tag_address=card_id)
                                        if equip.facility_name.facility_name in CL_BOOTH:
                                                fac = 'CL_BOOTH'
                                        elif equip.facility_name.facility_name in TCL_BOOTH: 
                                                fac = 'TCL_BOOTH'
                                        else:
                                                fac =  equip.facility_name.facility_name
                                        url = 'ids=TIPS.'+fac+'.TAG_DATA.'+card_id
                                except ObjectDoesNotExist:
                                        url = ""
                        req = requests.get('https://192.168.1.253:39320/iotgateway/read/?'+url, verify=False)
                        url = ''
                        # req = requests.get('https://192.169.0.14:39320/iotgateway/read/?ids=VRS.VRS_PLC.TAG_DATA.D8506', verify=False)
                        response = json.loads(req.text)
                        resp = response["readResults"]
                        print(resp,"***")
                        for data in resp:
                                ids = data['id'].split('.')
                                legends.append(ids[3])
                                g_data.append(round(data['v'], 2))
                                datetime_aar.append(datetime.datetime.now()) 


                        #                 data  = EquipmentDataLog.objects.filter(tag_address__tag_address=new_card_id).prefetch_related('tag_address').values('value', 'logged_at').order_by('-id')[:1200]
                        #                 for item in data:
                        #                         g_data.append(item['value'])
                        #                         if item['logged_at'] not in row2_time:
                        #                                 row2_time.append(item['logged_at'])
                        #                 row2_data.append({"name": new_card_id, "type": "line", "data":g_data})
                        # else:
                        #         data  = EquipmentDataLog.objects.filter(tag_address__tag_address=card_id).prefetch_related('tag_address').values('value','logged_at').order_by('-id')[:1200]
                        #         for item in data:
                        #                 g_data.append(item['value'])
                        #                 if item['logged_at'] not in row2_time:
                        #                         row2_time.append(item['logged_at'])
                        #         print(card_id, "********************")
                        #                 row2_data.append({"name": card_id, "type": "line", "data":g_data})
                                #         EquipmentDataLog.objects.filter(tag_address__tag_address=j).prefetch_related('tag_address').values('value').order_by('-id')[:1200])]})
                                #         print(row2_data)
                                # row2_time = [t.logged_at for t in list(EquipmentDataLog.objects.filter(
                                #         tag_address__tag_address=i).prefetch_related('tag_address').values('logged_at').order_by('-id')[:1200])]
                                # print(row2_time)
                        
                response = {"data": g_data,
                           "legends": legends,
                           "time": datetime_aar}

                return Response(response)
class faultAlarms(APIView):
        def get(self,request, format=None):
                active_fault_array =[]
                data = []
                tags_array = (
                                'CNV_DRV_111_M5308_FAULT',
                                'CNV_DRV_112_M5318_FAULT',
                                'CNV_DRV_113_M5328_FAULT',
                                'CNV_DRV_114_M5338_FAULT',
                                'CNV_DRV_115_M5348_FAULT',
                                'CNV_DRV_116_M5358_FAULT',
                                'CNV_DRV_117_M5368_FAULT'
                        )
                conveyor_faults = EquipTagsList.objects.filter(tag_address__in=tags_array)
                ip_add = KepwareModel.objects.get(iot_license="IOT")
                for fault_tag in conveyor_faults:
                        try:
                                kepware_request = requests.get('https://'+ip_add.ip_address+'/iotgateway/read/?ids=TIPS.'+fault_tag.facility_name.facility_name+'.TAG_DATA.'+fault_tag.tag_address, verify=False, timeout=0.10)
                                response =(json.loads(kepware_request.text))
                                if response['readResults'][0]['v'] == True and fault_tag.tag_address not in active_fault_array:
                                        active_fault_array.append(fault_tag.tag_address)
                                        data.append({"name":fault_tag.tag_address,
                                        "des": fault_tag.tag_description})
                                
                                elif response['readResults'][0]['v'] == False and fault_tag.tag_address in active_fault_array:
                                        active_fault_array.remove(fault_tag.tag_address)

                        except:
                                data.append({"name":fault_tag.tag_address,
                                        "des": "Communation Break"})
                                # return  Response(data)
                                                 
                        
                        
                
                                

                return Response(data)

class RealTimeData(APIView):
        def get(self, request, pk, format=None):
                theme_id = UserProfile.objects.get(user__id=pk)
                final_resp = []
                try:
                        temp_id = TemplateName.objects.get(template_name=theme_id.template)   
                except ObjectDoesNotExist as error:
                        return Response("Does Not exits")

                if TEST:
                        resp = DhashboardData()
                        resp = resp["readResults"]
                        for i in resp:
                                ids = i['id'].split('.')
                                final_resp.append({ids[2]: i['v']})
                        return Response(final_resp)
                        
                else:
                        get_url = KepwareModel.objects.get(iot_license='IOT')
                        url = 'https://'+get_url.ip_address+'/iotgateway/read/?'
                        tag_id = eval(temp_id.temp_cards)
                        tag_id_string = "&".join(tag_id)
                        try:
                                url = requests.get(url + tag_id_string, verify=False, timeout=20.00)
                                
                        except requests.exceptions.Timeout as err:
                                error = {"message":"Timeout Error"}
                                return Response(error)

                        except requests.exceptions.ConnectionError as e:
                                error = {"message":"Connection Error"}
                                return Response(error)
                        resp = json.loads(url.text)
                        resp = resp["readResults"]
                        for i in resp:
                                ids = i['id'].split('.')
                                value = round(i['v'], 2)
                        # value=i['v']
                                final_resp.append({ids[3]: value})
                return Response(final_resp)              