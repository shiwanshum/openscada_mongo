from celery import shared_task
from django.core.mail import EmailMessage
import json, requests, datetime
from accounts.models import UserProfile
from data_logs.models import EquipmentDataLog, ScriptLog, AlarmLog
from configuration.models import EquipmentList, EquipTagsList, AlarmList,FacilityName
from django.conf import settings
url = "https://www.fast2sms.com/dev/bulk"


headers = {'cache-control': "no-cache"}
tag_address_array = []

@shared_task
def send_email(fac_name, receiver, activity=None):
    subject = 'I-TIPS Alert For ' + fac_name
    if activity:
        body =  fac_name + ' activity deadline is tomorrow' + '\n \n Thanks & Regards \n OpenSCADA Support'
    else:
        body = fac_name + ' goes out of defined range at '+ str(datetime.datetime.now()) +' that may cause some issue. \n \n Thanks & Regards \n I-TIPS Support'
    sender = 'i-TIPS Support <'+settings.EMAIL_HOST_USER+'>'
    # receiver = ["mmishra@taikishaindia.com", "vpanda@taikishaindia.com", "ssurya@taikishaindia.com"]

    email = EmailMessage(subject,  body,  sender, receiver)
    email.send()
    return True

@shared_task
def send_sms(fac_name, receivers, activity=None):
    if activity:
        body =  fac_name + ' activity deadline is tomorrow' + '\n \n Thanks & Regards \n OpenSCADA Support'
    else:   
        body = 'I-TIPS Alert For '+  fac_name + ' goes out of defined range at '+ str(datetime.datetime.now())
    querystring = {
        "authorization":"MC8FPN15lZXwubKd6TnOLpsqoV9rUHBIciERzJmhSWtGjfY2e3PxKVAo6mSRjIlQd7OnhD2r3H1uZMtk",
        "sender_id":"TITIPS",
        "message":body,
        "language":"english",
        "route":"p",
        "numbers":receivers}
    result=requests.request("GET", url, headers=headers, params=querystring)    
    return True

@shared_task
def equip_log(response):
    timestamp = datetime.datetime.now().strftime('%y-%m-%d_%H:%M:%S')
    values =  response['readResults']
    for val in values:
        ids = val['id'].split('.')
        ids = ids[-1]

        if val['r'] == 'Tag quality is bad.':
            print("Invalid Tag Address")
             
        else:
            
            tag_obj = EquipTagsList.objects.get(tag_address=ids)
            equip_log=EquipmentDataLog()
            equip_log.tag_address=tag_obj
            equip_log.value=val['v']
            equip_log.equip_id=tag_obj.equip_id
            equip_log.facility=tag_obj.facility_name
            equip_log.project_name=tag_obj.project_name
            equip_log.equip_name=tag_obj.equip_id.equip_name
            equip_log.active=True
            equip_log.logged_at= timestamp
            equip_log.logged_at_date= datetime.datetime.now()
            equip_log.save()
            
    print('equip data logged')
    return True

@shared_task
def alarm_log(response):
    # tag_address_array = []
    for tag_add in response['readResults']:
        ids = tag_add['id'].split('.')
        ids = ids[-1]
        
        tag_obj = AlarmList.objects.get(tag_address=ids)
        TAA =  tag_add['v']
        # print(TAA, "**********")
        if TAA == 1 and tag_obj.tag_address not in tag_address_array:
            alarm_log=AlarmLog()
            alarm_log.type=tag_obj.alarm_type
            alarm_log.facility= FacilityName.objects.get(facility_name=tag_obj.facility_name.facility_name)
            alarm_log.i_o=tag_obj.tag_address
            alarm_log.name=tag_obj.alarm_text
            alarm_log. priority=tag_obj.priority
            alarm_log.starttime= datetime.datetime.now()
            alarm_log.acknowledged= "Pending"
            alarm_log.active=True
            alarm_log.save()
            tag_address_array.append(tag_obj.tag_address)

        elif TAA == 0 and tag_obj.tag_address in tag_address_array:
        
            try:
                alarm_log =AlarmLog.objects.filter(i_o=tag_obj.tag_address,active=True).update(active=False,endtime = datetime.datetime.now())
                tag_address_array.remove(tag_obj.tag_address)
            except:
                pass   
    print('alarm log logged..')
    return True

@shared_task
def get_plc_data(fac_name, response):
    final_resp = []
    kep_resp = response["readResults"]
    for i in kep_resp:
        eq_id = i['id'].replace("TIPS."+str(fac_name)+".", "") 
        status_type = eq_id.split("_")[4]
        eq_id = eq_id.split("_",4)[0:3]
        eq_id = '_'.join(eq_id)

        final_resp.append({'tag_id':eq_id,'value':i['v'], 'status_type':status_type})

    # print('plc data logged')
    return final_resp

@shared_task
def send_alert_email(fac_name, receivers, activity=None):
    subject = 'I-TIPS Alert For ' + fac_name
    if activity:
        body =  fac_name + ' activity deadline is tomorrow' + '\n \n Thanks & Regards \n OpenSCADA Support'
    else:
        body = fac_name + ' goes out of defined range at '+ str(datetime.datetime.now()) +' that may cause some issue. \n \n Thanks & Regards \n I-TIPS Support'
    sender = 'I-TIPS Support <vpanda@taikishaindia.com>'
    receiver = ["mmishra@taikishaindia.com", "vpanda@taikishaindia.com", "ssurya@taikishaindia.com"]
    email = EmailMessage(subject,  body,  sender, receiver)
    email.send()
    return True

def send_schedule_email(activity_name, receivers, activity=None):
    subject = request.POST.get('activity_name') + ' activity assigned for Equipment Maintenance Schedule', 
    body = request.POST.get('activity_name') + ' is registered for Equipment ID' + request.POST.get('equip_id') + '\n \n Thanks & Regards \n OpenSCADA Support', 
    sender = settings.EMAIL_HOST_USER,
    receiver = receivers
    email = EmailMessage(subject,  body,  sender, receiver)
    email.send()
    
    return True


# @shared_task
# def script_log(script_name, status, last_logged_at):
#     if equip_log(response) or alarm_log(response):
#         script_log_obj = ScriptLog()
#         script_log_obj.script_name = script_name      
#         script_log_obj.status = status        
#         script_log_obj.last_logged_at = datetime.datetime.now()
#         script_log_obj.save()

#     return True         
  
