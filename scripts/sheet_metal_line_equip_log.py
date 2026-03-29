import time,threading
import datetime, requests
from configuration.models import EquipmentList, FacilityName, ProjectName, EquipTagsList,KepwareModel
import json, psycopg2
from data_logs.models import EquipmentDataLog, ScriptLog
from django.db.models import Q
import random
from random import randrange
from math import *
from alert.tasks import equip_log
import urllib3
import time
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

TEST = False

def run():

    if TEST:
        url=requests.get("http://127.0.0.1:8000//data_logs/logs/get_equip_list/", verify=False)
        print("data1")
        url2=requests.get("http://127.0.0.1:8000//data_logs/logs/get_equip_list_bool/", verify=False)
        print("data")

    else:    

        try:
            script_log_obj = ScriptLog.objects.get(script_name="sheet_metal_line_equip_log")
            script_log_obj.status = True
            script_log_obj.last_logged_at = datetime.datetime.now()
            script_log_obj.save()
        except:
            script_log_obj = ScriptLog()
            script_log_obj.script_name = "sheet_metal_line_equip_log"
            script_log_obj.last_logged_at = datetime.datetime.now()  
            script_log_obj.status = True
            script_log_obj.save()   
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        datestamp = datetime.datetime.now()
    
        equip_list =EquipTagsList.objects.filter(project_name__project_name='SHEET_METAL_LINE').exclude(facility_name__facility_name__in=['AND_PLC'])
        print("sheet metal equip data log")
        url = KepwareModel.objects.get(iot_license = 'IOT') 
        eq = len(equip_list)/99
        # print(eq)
        # print(ceil(eq))

        url = 'https://'+url.ip_address+'/iotgateway/read/?'
        
        response = ""

        for i in range(ceil(eq)):
            # print(i)
            tag_list = []
            for tag_add in  equip_list[i*99:(i+1)*99]:
                # print(tag_add.tag_address)
                if tag_add.facility_name.facility_name == 'SML_CONVEYOR':
                    tag_list.append("ids=TIPS.SML_OVEN.TAG_DATA."+ tag_add.tag_address)
                    tag_id_string="&".join(tag_list)
                else:

                    tag_list.append("ids=TIPS." + tag_add.facility_name.facility_name +".TAG_DATA."+ tag_add.tag_address)
                    tag_id_string="&".join(tag_list)


                try:
                    rew = requests.get(url+tag_id_string, verify=False)
                    if rew:
                        response = json.loads(rew.text)

                except Exception as e:
                    print(e)
                    time.sleep(60)



            if response != "":
                # print("response",response)
                equip_log(response)

        script_log_objs = ScriptLog.objects.get(id=script_log_obj.id)
        script_log_objs.status = False
        script_log_objs.last_logged_at = datetime.datetime.now()
        script_log_objs.save()

    threading.Timer(10, run).start()
