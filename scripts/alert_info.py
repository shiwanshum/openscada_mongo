import psycopg2
import time,threading
import datetime, requests
from alert.models import Alert
from configuration.models import KepwareModel
import json
from scada.views import get_plc_data_kep
from alert.tasks import send_email, send_sms
from accounts.models import UserProfile
from accounts.utils import send_sms_to_client
from django.core.exceptions import ObjectDoesNotExist

def run():
    queryset = Alert.objects.all()
    push_notification = []
    for object_1 in queryset:
        
        response = check_current_value(object_1.tag_address.facility_name.facility_name, object_1.tag_address.tag_address)
        print(response)
        if response:

            if response > int(object_1.min_value) or response < int(object_1.max_value):
                if object_1.sms:
                    
                    # sms_alert.append(object_1.tag_description)
                    users = UserProfile.objects.filter(level__user_level=object_1.sms_level)
                    receivers = ""
                    for user_phone in users:
                        receivers += user_phone.phone+","
                    sms_body = 'I-TIPS Alert For '+  object_1.tag_address.tag_address + ' goes out of defined range at '+ str(datetime.datetime.now())
                    send_sms_to_client(sms_body, receivers)
                    # send_sms.delay(object_1.tag_address.facility_name.facility_name, receivers)
                elif object_1.email:
                    # mail_alert.append(object_1.tag_description)
                    users = UserProfile.objects.filter(level__user_level=object_1.email_level)
                    receivers = []
                    print(users)
                    for user_email in users:
                        receivers.append(user_email.user.email)
        
                    send_email(object_1.tag_address.facility_name.facility_name, receivers)
                elif object_1.push:
                    push_notification.append(object_1.tag_description)    
            elif response == True:
                if object_1.sms:
                    # sms_alert.append(object_1.tag_description)
                    users = UserProfile.objects.filter(level__user_level=object_1.sms_level)
                    receivers = ""
                    for user_phone in users:
                        receivers += user_phone.phone+","
                    sms_body = 'I-TIPS Alert For '+  object_1.tag_address.tag_address + ' goes out of defined range at '+ str(datetime.datetime.now())
                    send_sms_to_client(sms_body, receivers)
                    # send_sms.delay(object_1.tag_address.facility_name.facility_name, receivers)
                elif object_1.email:
                    # mail_alert.append(object_1.tag_description)
                    users = UserProfile.objects.filter(level__user_level=object_1.email_level)
                    receivers = []
                    for user_email in users:
                        receivers.append(user_email.user.email)
                    send_email(object_1.tag_address.facility_name.facility_name, receivers)
                elif object_1.push:
                    push_notification.append(object_1.tag_description)

        threading.Timer(600, run).start()


def check_current_value(fac_name, tag_id):
    get_url = KepwareModel.objects.last()
    url = 'https://'+get_url.ip_address+'/iotgateway/read/?'
    cl_booth_data = ['CL_SLUDGER','CL_AIR_SUPPLY_UNIT', 'CL_BOOTH']
    tcl_booth_data = ['TCL_SLUDGER','TCL_AIR_SUPPLY_UNIT', 'TCL_BOOTH']
    if fac_name in cl_booth_data:
        tag_id_string = "ids=TIPS.CL_BOOTH.TAG_DATA."+tag_id

    elif fac_name in tcl_booth_data:
        tag_id_string = "ids=TIPS.TCL_BOOTH.TAG_DATA."+tag_id

    else:
        tag_id_string = "ids=TIPS."+fac_name+".TAG_DATA."+tag_id
    print(url + tag_id_string)
    try:
        response = json.loads(requests.get(url+tag_id_string, verify=False).text)
        print(response)
    except ObjectDoesNotExist:
        raise Http404 
    return response['readResults'][0]['v']
    