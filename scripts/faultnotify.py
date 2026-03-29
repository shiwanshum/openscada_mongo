from django.core.mail import EmailMessage
import requests, json, threading, datetime
from  accounts.models import UserProfile
from configuration.models import EquipTagsList
import requests
from django.conf import settings
# array 
min_array = []
max_array = []

active_fault_array = list([])
# url = "https://www.fast2sms.com/dev/bulk"


headers = {'cache-control': "no-cache"}




def run():
    receiver = []
    receivers_array_mobile = ''
    
    for receivers in UserProfile.objects.filter(level__user_level="level_1"):
        receiver.append(receivers.email,)
        if  receivers_array_mobile == '':
            receivers_array_mobile = "".join((receivers_array_mobile, receivers.phone))
        else:
            receivers_array_mobile = ",".join((receivers_array_mobile, receivers.phone)) 
        

    try:
        tags_array = (
                    'CNV_DRV_111_M5308_FAULT',
                    'CNV_DRV_112_M5318_FAULT',
                    'CNV_DRV_113_M5328_FAULT',
                    'CNV_DRV_114_M5338_FAULT',
                    'CNV_DRV_115_M5348_FAULT',
                    'CNV_DRV_116_M5358_FAULT',
                    'CNV_DRV_117_M5368_FAULT'
        )
        conveyor_faults = EquipTagsList.objects.filter(tag_address__in=tags_array)
        for fault_tag in conveyor_faults: 
            kepware_request = requests.get('https://192.168.1.253:39320/iotgateway/read/?ids=TIPS.CL_CONVEYOR.TAG_DATA.'+fault_tag.tag_address, verify=False)
            response =(json.loads(kepware_request.text))
            if response['readResults'][0]['v'] == True and fault_tag.tag_address not in active_fault_array:
                active_fault_array.append(fault_tag.tag_address)
                email = EmailMessage('ITIPS Alert For ' + fault_tag.tag_description,  'Your Conveyor  '+ fault_tag.tag_description +' is at fault condition.  \n \n Thanks & Regards \n ITIPS Support', 'i-TIPS Support <'+settings.EMAIL_HOST_USER+'>', receiver)
                email.send()
                # numbers = ",".join()
                sms_body = 'Your Conveyor  '+ fault_tag.tag_description +' is at fault condition. \n \n i-TIPS Support'
                sms = send_sms_to_client(sms_body, receivers_array_mobile)
                # querystring = {"authorization":"MC8FPN15lZXwubKd6TnOLpsqoV9rUHBIciERzJmhSWtGjfY2e3PxKVAo6mSRjIlQd7OnhD2r3H1uZMtk","sender_id":"TSSSUP","message":'Your Conveyor  '+ fault_tag.tag_description +' is at fault condition. \n \n i-TIPS Support',"language":"english","route":"p","numbers":numbers}
                # result=requests.request("GET", url, headers=headers, params=querystring)
                 
            elif response['readResults'][0]['v'] == False and fault_tag.tag_address in active_fault_array:
                
                active_fault_array.remove(fault_tag.tag_address)
    except:
        pass

    threading.Timer(0.001, run).start()        