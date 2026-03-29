# import psycopg2
# import win32com.client
# import pythoncom

import time,threading
import datetime, requests
# from django.contrib.sessions.backends.db import SessionStore
# from alarm.models import alarmlog, alarmlist
from PlantMimics.models import PlantEquipments, PlantEquipmentData
import requests
import json
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def run():
    try:

        equips = PlantEquipments.objects.all()
        for name in equips:
            equip_data_db = PlantEquipmentData()
            equip_curr = requests.get('https://192.160.1.245:39320/iotgateway/read/?ids=TSS.TSS.PRETREATMENT.CURR_'+str(name.name), verify=False)
            objects =(json.loads(equip_curr.text))
            for object in objects['readResults']:
                # print(object['v'])
                equip_data_db.current = object['v']
                equip_data_db.equip_id_id = name.id
                # print(name.id)


            equip_freq = requests.get('https://192.160.1.245:39320/iotgateway/read/?ids=TSS.TSS.PRETREATMENT.FREQ_'+str(name.name), verify=False)
            objects =(json.loads(equip_freq.text))
            for object in objects['readResults']:
                # print(object['v'])
                equip_data_db.frequency = object['v']


            equip_temp = requests.get('https://192.160.1.245:39320/iotgateway/read/?ids=TSS.TSS.PRETREATMENT.TEMP_'+str(name.name), verify=False)
            objects =(json.loads(equip_temp.text))
            for object in objects['readResults']:
                # print(object['v'])
                equip_data_db.temperature = object['v']

            equip_vib = requests.get('https://192.160.1.245:39320/iotgateway/read/?ids=TSS.TSS.PRETREATMENT.VIB_'+str(name.name), verify=False)
            objects =(json.loads(equip_vib.text))
            for object in objects['readResults']:
                # print(object['v'])
                equip_data_db.vibration = object['v']
                equip_data_db.save()
    except:
        pass





    threading.Timer(0.1, run).start()
