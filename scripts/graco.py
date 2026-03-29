import time,threading
import datetime, requests
from sample_echart_filter.models import Pozyxdata
import requests
from django.contrib.sessions.backends.db import SessionStore
import json
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def run():
    s = SessionStore()
    pozyx_data = Pozyxdata()
    pozyx_data.name = "Point 1"
    pozyx_data.save()
    s['id'] = pozyx_data.id
    s.save()
    try:

        pos_trigger = requests.get('https://192.160.1.245:39320/iotgateway/read/?ids=TSS.TSS.Pozyx.X12', verify=False)
        trigger_obj =(json.loads(pos_trigger.text))

        for trigger in trigger_obj['readResults']:
            print("Value is :     ",trigger['v'])
            if trigger['v']==True:
                scan_save = Pozyxdata.objects.get(id=s['id'])
                scan_save.name = "Point 1"
                scan_save.scantime_start =datetime.datetime.now()
                scan_save.save()
                print("Successssssssssssssssssssssssss")
                pos_1 = requests.get('https://192.160.1.245:39320/iotgateway/read/?ids=TSS.TSS.Pozyx.Y40', verify=False)
                pos_obj =(json.loads(pos_1.text))
                scan_end = Pozyxdata.objects.get(id=s['id'])
                for position in pos_obj['readResults']:
                    print(position['v'])
                    if position['v']==True:
                        print("Logginggggggggggggg")
                        scan_end.scantime_end =  datetime.datetime.now()
                        scan_end.save()





        dispense_trig = requests.get('https://192.160.1.245:39320/iotgateway/read/?ids=TSS.TSS.Pozyx.Y46', verify=False)
        dispense_obj =(json.loads(dispense_trig.text))
        opr_save = Pozyxdata.objects.get(id=s['id'])
        # print(disp_sess)
        for dispense in dispense_obj['readResults']:
            print(dispense['v'])
            if dispense['v']==True:
                print("dispensing on")
                opr_save.opreration_start =  datetime.datetime.now()
                opr_save.save()

            dispense_off_trig = requests.get('https://192.160.1.245:39320/iotgateway/read/?ids=TSS.TSS.Pozyx.Y46', verify=False)
            dispense_off_obj =(json.loads(dispense_off_trig.text))
            opr_end = Pozyxdata.objects.get(id=s['id'])
            for dispense_off in dispense_off_obj['readResults']:

                print(dispense_off['v'])
                if dispense_off['v']==False:
                    print("dispensing off")
                    opr_end.opreration_end =  datetime.datetime.now()
                    opr_end.save()
                    del request.session['id']




























                        #
                        #
                        #
                        # pozyx_data.opreration_start =datetime.datetime.now()
                        # pozyx_data.opreration_end =datetime.datetime.now()



    # if equip_curr = requests.get('https://192.160.1.245:39320/iotgateway/read/?ids=TSS.TSS.Pozyx.M701', verify=False):
    #     objects =(json.loads(equip_curr.text))
    #     for object in objects['readResults']:
    #             pozyx_data = Pozyxdata()
    #             pozyx_data.name = "Point 1"
    #             pozyx_data.scantime_start =
    #             pozyx_data.scantime_end =
    #             pozyx_data.opreration_start =
    #             pozyx_data.opreration_end =
    #             pozyx_data.save()
    #
    #
    # if equip_curr = requests.get('https://192.160.1.245:39320/iotgateway/read/?ids=TSS.TSS.Pozyx.M702', verify=False):
    #     objects =(json.loads(equip_curr.text))
    #     for object in objects['readResults']:
    #             pozyx_data = Pozyxdata()
    #             pozyx_data.name = "Point 1"
    #             pozyx_data.scantime_start =
    #             pozyx_data.scantime_end =
    #             pozyx_data.opreration_start =
    #             pozyx_data.opreration_end =
    #             pozyx_data.save()
    #
    # if equip_curr = requests.get('https://192.160.1.245:39320/iotgateway/read/?ids=TSS.TSS.Pozyx.M703', verify=False):
    #     objects =(json.loads(equip_curr.text))
    #     for object in objects['readResults']:
    #             pozyx_data = Pozyxdata()
    #             pozyx_data.name = "Point 1"
    #             pozyx_data.scantime_start =
    #             pozyx_data.scantime_end =
    #             pozyx_data.opreration_start =
    #             pozyx_data.opreration_end =
    #             pozyx_data.save()
    #
    # if equip_curr = requests.get('https://192.160.1.245:39320/iotgateway/read/?ids=TSS.TSS.Pozyx.M704', verify=False):
    #     objects =(json.loads(equip_curr.text))
    #     for object in objects['readResults']:
    #             pozyx_data = Pozyxdata()
    #             pozyx_data.name = "Point 1"
    #             pozyx_data.scantime_start =
    #             pozyx_data.scantime_end =
    #             pozyx_data.opreration_start =
    #             pozyx_data.opreration_end =
    #             pozyx_data.save()
    #
    # if equip_curr = requests.get('https://192.160.1.245:39320/iotgateway/read/?ids=TSS.TSS.Pozyx.M705', verify=False):
    #     objects =(json.loads(equip_curr.text))
    #     for object in objects['readResults']:
    #             pozyx_data = Pozyxdata()
    #             pozyx_data.name = "Point 1"
    #             pozyx_data.scantime_start =
    #             pozyx_data.scantime_end =
    #             pozyx_data.opreration_start =
    #             pozyx_data.opreration_end =
    #             pozyx_data.save()
    except:
        pass


    threading.Timer(1, run).start()
