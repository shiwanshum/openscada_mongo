import psycopg2
import time,threading
import datetime, requests
from configuration.models import   AlarmList
from data_logs.models import AlarmLog
from random import randrange , shuffle,sample
import json
import random


tag_address_array = []

def run():

    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
    datestamp = datetime.datetime.now()
    list = AlarmList.objects.all()
    for tag_add in list:
        # print (tag_add.tag_address)
        # try:
            # alarm = requests.get('https://192.162.2.122:39320/iotgateway/read/?ids=TSS.TSS1.'+str(tag_add.tag_address), verify=False)
            # response =(json.loads(alarm.text))
            # print(str(response['readResults'][0]['v'])+ "_" +str(tag_add.tag_address))
            # print(response['readResults'][0]['v'])
            # for object in response['readResults']:
            # TAA =  response['readResults'][0]['v']
            TAA = randrange(2)
            
            
            if (TAA == 1 and tag_add.tag_address not in tag_address_array):
                a_list =  AlarmList.objects.filter(tag_address=tag_add.tag_address)
                
                alarm_log = AlarmLog()
                alarm_log.type = "Warning"
                alarm_log.zone = randrange(3)
                alarm_log.i_o = tag_add.tag_address
                alarm_log.name = "Puc_111"
                choices = ["P1","P2","P3"]
                alarm_log.priority =random.choice(choices)
                alarm_log.starttime = datestamp
                alarm_log.acknowledged = "Pending"
                alarm_log.active =True
                alarm_log.save()
                tag_address_array.append(tag_add.tag_address)


            elif(TAA == 0 and tag_add.tag_address in tag_address_array):
                # print("Entering Deleting Functionss .......................................................................................................................")
                test =AlarmLog.objects.get(i_o=tag_add.tag_address ,active=True )
                test.active =False
                test.endtime =  datetime.datetime.now()
                test.save()
                tag_address_array.remove(tag_add.tag_address)

        # except Exception as e:
        #     pass
            # if (TAA == 1 and tag_add.tag_address not in tag_address_array):
            #     list =  AlarmList.objects.filter(tag_address=tag_add.tag_address)
            #     alarm_log = AlarmLog()
            #     alarm_log.type = "Warning"
            #     alarm_log.zone =random.randrange(3)
            #     alarm_log.i_o =tag_add.tag_address
            #     alarm_log.name = "Puc_111"
            #     alarm_log.priority = list.priority
            #     alarm_log.starttime = datestamp
            #     alarm_log.acknowledged = "Pending"
            #     alarm_log.active =True
            #     alarm_log.save()
            #     tag_address_array.append(tag_add.tag_address)
                
            # elif(TAA == 0 and tag_add.tag_address in tag_address_array):
            #     print("Entering Deleting Function.......................................................................................................................")
            #     test =AlarmLog.objects.get(i_o=tag_add.tag_address ,active=True )
            #     test.active =False
            #     test.endtime =  datetime.datetime.now()
            #     test.save()
            #     tag_address_array.remove(tag_add.tag_address)


           
           

            


        #    print(tag_address_array)

    threading.Timer(1, run).start()
