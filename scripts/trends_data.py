import psycopg2
import time,threading
import datetime, requests
from Trends.models import Trends, TrendsData
import json, csv, random


def run():
    list_data = Trends.objects.all()
    for equip in list_data:
        # list =  EquipmentList.objects.get(equip_id=equip.equip_id)
        equip_log=TrendsData()
        equip_log.facility=equip
        equip_log.tag_name=equip.fac_tag_name
        equip_log.data=random.randrange(10, 30)
        equip_log.save()
        print(equip_log)
    threading.Timer(1, run).start()