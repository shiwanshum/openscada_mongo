import psycopg2
import win32com.client
import pythoncom
import time,threading
import datetime, requests
from django.contrib.sessions.backends.db import SessionStore
from alarm.models import alarmlog, alarmlist
#
# try:
#     conn= psycopg2.connect(host='localhost', database="taikisha_pd", user='tss', password='Taikisha@1124')
# except:
#     print ("Error in Connecting")
# cur = conn.cursor()

# cur.execute("SELECT * FROM alarm_alarmlist ")
# rows = cur.fetchone()
# dicts = []
# for r in rows:
#     dicts.append(dict(r))








alarms = {
    "L1500": "Water rinse1 Abnormal",
    "L1501": "Oven Temperature Abnormal",
    "L1502": "Conveyor Stopped",
    "L1503": "Booth ASU Fan Tripped",
}

def run():
    s = SessionStore()
    pythoncom.CoInitialize()
    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
    datestamp = datetime.datetime.now()

    ack = "Pending"
    client = win32com.client.Dispatch('OpcLabs.EasyOpc.DataAccess.EasyDAClient')
    list = alarmlist.objects.all()
    for i_os in list:
        # print (i_os.i_o)

        TAA =  client.ReadItemValue('', 'Kepware.KEPServerEX.V6', 'TSS.TSS.Alarms.'+str(i_os.i_o))
        try:
            if (TAA == 1):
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
                s['id'] = alarm_log.id
                s.save()
            

            elif(TAA == 0):
                test = alarmlog.objects.get(id=s['id'])
                test.active =False
                test.endtime =  datetime.datetime.now()
                test.save()
                del request.session['id']
                break

        except Exception as e:
            pass
    #
    #     # cur.execute('INSERT INTO alarm_alarmlog(type,zone,i_o,name,priority,starttime,endtime,acknowledged) VALUES (%s, %s, %s, %s,%s,%s,%s,%s)' ,("Warning","PRETREATMENT","L1500", alarms['L1500'],"P2",datestamp,datestamp,"Pending"))
    #     # conn.commit()
    #
    #
    #  if (L1501 == 1):
    #     alarm_log = alarmlog()
    #     alarm_log.type = "Fault"
    #     alarm_log.zone = "OVEN"
    #     alarm_log.i_o  =  "L1501"
    #     alarm_log.name = alarms['L1501']
    #     alarm_log.priority = "P1"
    #     alarm_log.starttime = datestamp
    #     alarm_log.acknowledged = "Pending"
    #     alarm_log.active =True
    #     alarm_log.save()
    # elif(L1501 == 0):
    #
    #         alarm_log.active =False
    #         alarm_log.endtime =  datetime.datetime.now()
    #         alarm_log.save()
    #     # print ("2******************")
    #     # cur.execute('INSERT INTO alarm_alarmlog(type,zone,i_o,name,priority,starttime,endtime,acknowledged) VALUES (%s, %s, %s, %s,%s,%s,%s,%s)' ,("Fault","OVEN","L1501", alarms['L1501'],"P1",datestamp,datestamp,"Pending"))
    #     # conn.commit()
    # elif (L1502 == 1):
    #     alarm_log = alarmlog()
    #     alarm_log.type = "Fault"
    #     alarm_log.zone = "CONVEYOR"
    #     alarm_log.i_o  =  "L1502"
    #     alarm_log.name = alarms['L1502']
    #     alarm_log.priority = "P1"
    #     alarm_log.starttime = datestamp
    #     alarm_log.acknowledged = "Pending"
    #     alarm_log.active =True
    #     alarm_log.save()
    #     if (L1502 == 0):
    #         print("active false")
    #         alarm_log.active =False
    #         alarm_log.endtime =  datetime.datetime.now()
    #         alarm_log.save()
    #     # print ("3****************")
    #     # cur.execute('INSERT INTO alarm_alarmlog(type,zone,i_o,name,priority,starttime,endtime,acknowledged) VALUES (%s, %s, %s, %s,%s,%s,%s,%s)' ,("Fault","CONVEYOR","L1502", alarms['L1502'],"P1",datestamp,datestamp,"Pending"))
    #     # conn.commit()
    #
    # elif (L1503 == 1):
    #     alarm_log = alarmlog()
    #     alarm_log.type = "Info"
    #     alarm_log.zone = "BOOTH"
    #     alarm_log.i_o  =  "L1503"
    #     alarm_log.name = alarms['L1503']
    #     alarm_log.priority = "P3"
    #     alarm_log.starttime = datestamp
    #     alarm_log.acknowledged = "Pending"
    #     alarm_log.active =True
    #     alarm_log.save()
    #     if (L1503 == 0):
    #         print("active false")
    #         alarm_log.active =False
    #         alarm_log.endtime =  datetime.datetime.now()
    #         alarm_log.save()
    #     # print ("4444444444444444")
    #     # cur.execute('INSERT INTO alarm_alarmlog(type,zone,i_o,name,priority,starttime,endtime,acknowledged) VALUES (%s, %s, %s, %s,%s,%s,%s,%s)' ,("Info","BOOTH","L1503", alarms['L1503'],"P3",datestamp,datestamp,"Pending"))
    #     # conn.commit()
    #
    #
    threading.Timer(1, run).start()
