import psycopg2
import time,threading
import datetime, requests
from configuration.models import   AlarmList , EquipmentList
from data_logs.models import EquipmentLog
import random
import json

equip_id_array = []

def run():

    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
    datestamp = datetime.datetime.now()
    list = EquipmentList.objects.all()
    for equip in list:
        # list =  EquipmentList.objects.get(equip_id=equip.equip_id)
        equip_log=EquipmentLog()
        equip_log.equip_id=equip
        equip_log.temperature=random.random()
        equip_log.vibration=random.random()
        equip_log.frequency=random.random()
        equip_log.current=random.random()
        equip_log.save()
        equip_id_array.append(equip.equip_id)
        
        # print(equip_id_array)

    threading.Timer(1, run).start()