import psycopg2
import time,threading
import datetime, requests

from alarm.models import alarmlog, alarmlist
import json
# import request
i_o_array = []



def run():
    # print (requests.session)
    # sessions = Session.objects.all()
    # for
    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
    datestamp = datetime.datetime.now()
    list = alarmlist.objects.filter(zone="ASU")
    for i_os in list:
        try:
            alarm = requests.get('https://192.162.2.122:39320/iotgateway/read/?ids=TSS.TSS1.'+str(i_os.i_o), verify=False)
            response =(json.loads(alarm.text))
            # print(str(response['readResults'][0]['v'])+ "_" +str(i_os.i_o))
            TAA =  response['readResults'][0]['v']
            # if(TAA == 1 and i_os.i_o not in i_o_array):
            #     i_o_array.append(i_os.i_o)

            if (TAA == 1 and i_os.i_o not in i_o_array):
                list = alarmlist.objects.get(i_o=i_os.i_o)
                alarm_log = alarmlog()
                alarm_log.type = list.type
                alarm_log.zone =list.zone
                alarm_log.i_o  = i_os.i_o
                alarm_log.name = list.name
                alarm_log.priority = list.priority
                alarm_log.starttime = datestamp
                alarm_log.acknowledged = "Pending"
                alarm_log.active =True
                alarm_log.save()
                i_o_array.append(i_os.i_o)
                # print(str(i_os.i_o)+"  "+"initialized...........")
                

            elif(TAA == 0 and i_os.i_o in i_o_array):
                # print("Entering Deleting Function .......................................................................................................................")
                test = alarmlog.objects.get(i_o=i_os.i_o ,active=True )
                test.active =False
                test.endtime =  datetime.datetime.now()
                test.save()
                i_o_array.remove(i_os.i_o)
                # print("deleted......")
        except Exception as e:
            pass



        # print(i_o_array)



    threading.Timer(0.001, run).start()
