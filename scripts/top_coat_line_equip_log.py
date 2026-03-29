import time,threading
import datetime, requests
from configuration.models import EquipmentList, FacilityName, ProjectName, EquipTagsList,KepwareModel
import json, psycopg2
from data_logs.models import EquipmentDataLog,ScriptLog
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
        url=requests.get("http://i_tips.taikisha-tech.com/data_logs/logs/get_equip_list/", verify=False)
        print("data1")
        url2=requests.get("http://i_tips.taikisha-tech.com/data_logs/logs/get_equip_list_bool/", verify=False)
        print("data")
    else:    
        try:
            script_log_obj = ScriptLog.objects.get(script_name="top_coat_line_equip_log")
            script_log_obj.status = True
            script_log_obj.last_logged_at = datetime.datetime.now()
            script_log_obj.save()
        except:
            script_log_obj = ScriptLog()
            script_log_obj.script_name = "top_coat_line_equip_log"
            script_log_obj.last_logged_at = datetime.datetime.now()  
            script_log_obj.status = True
            script_log_obj.save()   
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        datestamp = datetime.datetime.now()
     
        equip_list =EquipTagsList.objects.filter(project_name__project_name='TOP_COAT_LINE').exclude(facility_name__facility_name__in=['AND_PLB'])
        url = KepwareModel.objects.get(iot_license = 'IOT') 
        eq = len(equip_list)/99
    
        url = 'https://'+url.ip_address+'/iotgateway/read/?'
        print("top coat equip data log")
        response = ""
        booth_data = ['TCL_SLUDGER','TCL_AIR_SUPPLY_UNIT', 'TCL_BOOTH']
        for i in range(ceil(eq)):
            # print(i)
            tag_list = []
            for tag_add in  equip_list[i*99:(i+1)*99]:
                # print(tag_add.tag_address)
                if tag_add.facility_name.facility_name in booth_data:
                    # print("iffff**************")
                    tag_list.append("ids=TIPS.TCL_BOOTH.TAG_DATA."+ tag_add.tag_address)
                    tag_id_string="&".join(tag_list)
                elif tag_add.facility_name.facility_name == 'TCL_CONVEYOR':
                    tag_list.append("ids=TIPS.TCL_OVEN.TAG_DATA."+ tag_add.tag_address)
                    tag_id_string="&".join(tag_list)    
                else:
                    # print("elseeeee****")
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
                equip_log(response)
    
        script_log_objs = ScriptLog.objects.get(id=script_log_obj.id)
        script_log_objs.status = False
        script_log_objs.last_logged_at = datetime.datetime.now()
        script_log_objs.save()

    threading.Timer(10, run).start()
