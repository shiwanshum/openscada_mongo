import time,threading
import datetime, requests
from configuration.models import EquipmentList, FacilityName, ProjectName, EquipTagsList,KepwareModel
import json, psycopg2
from data_logs.models import EquipmentDataLog, ScriptLog
from django.db.models import Q
import random
from random import randrange
from django.core.exceptions import ObjectDoesNotExist
from alert.tasks import equip_log
import urllib3
import time
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
from math import *

TEST = False


def run():


    if TEST:
        url=requests.get("http://i_tips.taikisha-tech.com/data_logs/logs/get_equip_list/", verify=False)
        print("data1")
        url2=requests.get("http://i_tips.taikisha-tech.com/data_logs/logs/get_equip_list_bool/", verify=False)
        print("data")
    else:    
        try:
            script_log_obj = ScriptLog.objects.get(script_name="chassis_conveyor_equip_log")
            script_log_obj.status = True
            script_log_obj.last_logged_at = datetime.datetime.now()
            script_log_obj.save()
        except:
            script_log_obj = ScriptLog()
            script_log_obj.script_name = "chassis_conveyor_equip_log"
            script_log_obj.last_logged_at = datetime.datetime.now()  
            script_log_obj.status = True
            script_log_obj.save()     
        timestamp = datetime.datetime.now().strftime('%y-%m-%d_%H:%M:%S')
        datestamp = datetime.datetime.now()
    
        equip_list =EquipTagsList.objects.filter(facility_name__facility_name= 'CL_CONVEYOR')        
        print("conveyor equip data log")
        url = KepwareModel.objects.get(iot_license = 'IOT') 
        eq = len(equip_list)/99

        url = 'https://'+url.ip_address+'/iotgateway/read/?'

        response = ""
        for i in range(ceil(eq)):
            tag_list = []
            for tag_add in  equip_list[i*99:(i+1)*99]:
                tag_list.append("ids=TIPS." + tag_add.facility_name.facility_name +".TAG_DATA."+ tag_add.tag_address)
                tag_id_string="&".join(tag_list)
                # print(tag_id_string, "*****************")


            try:
                rew = requests.get(url+tag_id_string, verify=False)
                if rew:
                   response = json.loads(rew.text)
                        # print(response)


            except:
                print("Network Error")
                time.sleep(60)



            if response != "":
                equip_log(response)

        script_log_objs = ScriptLog.objects.get(id=script_log_obj.id)
        script_log_objs.status = False
        script_log_objs.last_logged_at = datetime.datetime.now()
        script_log_objs.save()


    threading.Timer(10, run).start()
