import time,threading
import datetime, requests
from configuration.models import EquipmentList,FacilityName,ProjectName,EquipTagsList,AlarmList,KepwareModel
import json, psycopg2
from data_logs.models import EquipmentDataLog,AlarmLog,ScriptLog
from django.db.models import Q
import random
from random import randrange
from django.core.exceptions import ObjectDoesNotExist
from math import *
from alert.tasks import alarm_log
import urllib3
import time
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


TEST = False
tag_address_array = []

def run():
    if TEST:
        url=requests.get("http://i_tips.taikisha-tech.com/data_logs/logs/get_alarm_list/", verify=False)
        print("data") 

    else:
            try:
                script_log_obj = ScriptLog.objects.get(script_name="top_coat_line_alarm_log")
                script_log_obj.status = True
                script_log_obj.last_logged_at = datetime.datetime.now()
                script_log_obj.save()
            except:
                script_log_obj = ScriptLog()
                script_log_obj.script_name = "top_coat_line_alarm_log"
                script_log_obj.last_logged_at = datetime.datetime.now()  
                script_log_obj.status = True
                script_log_obj.save()  
            timestamp = datetime.datetime.now().strftime("%H:%M:%S")
            datestamp = datetime.datetime.now()

            alarm_list =AlarmList.objects.filter(project_name= '2')
            print('top_coat_line_alarm_log')
            url = KepwareModel.objects.get(iot_license = 'IOT')
            eq = len(alarm_list)/150

            url = 'https://'+url.ip_address+'/iotgateway/read/?'

            response = ""
            booth_data = ['TCL_BOOTH','TCL_AIR_SUPPLY_UNIT','TCL_SLUDGER']
            for i in range(ceil(eq)):
                tag_list = []
                for tag_add in  alarm_list[i*150:(i+1)*150]:
                    if tag_add.facility_name.facility_name in booth_data:
                        tag_list.append("ids=TIPS.TCL_BOOTH.ALARMS."+ tag_add.tag_address)
                        tag_id_string="&".join(tag_list)
                    else:    
                        tag_list.append("ids=TIPS." + tag_add.facility_name.facility_name +".ALARMS."+ tag_add.tag_address)
                        tag_id_string="&".join(tag_list)

                try:
                    rew = requests.get(url+tag_id_string, verify=False)
                    if rew:
                        response = json.loads(rew.text)

                except:
                    print("Network Error")
                    time.sleep(60)



                if response != "":
                    alarm_log(response)

            script_log_objs = ScriptLog.objects.get(id=script_log_obj.id)
            script_log_objs.status = False
            script_log_objs.last_logged_at = datetime.datetime.now()
            script_log_objs.save()

    threading.Timer(3, run).start()
