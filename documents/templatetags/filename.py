import os, datetime, json
from django import template
from data_logs.models import AlarmLog
from accounts.models import Thread, ChatMessage
from django.contrib.auth.models import User
from configuration.models import EquipTagsList
register = template.Library()
import datetime, requests
# from robots.models import *
from qr.models import EquipmentMaintenance

@register.filter
def getfilename(value):
    return os.path.basename(value.file.name)

@register.simple_tag
def get_activities():
    today = datetime.datetime.now().date()
    tomorrow = today + datetime.timedelta(days=2)
    activity = EquipmentMaintenance.objects.filter(to_date__lte=tomorrow,to_date__gte=today)
    return activity

@register.simple_tag
def conv_alerts():
    active_fault_array =[]
    data = []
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
        try:
            kepware_request = requests.get('https://192.168.1.253:39320/iotgateway/read/?ids=TIPS.CL_CONVEYOR.TAG_DATA.'+fault_tag.tag_address, verify=False, timeout=0.10)
            
        except:
            data.append({"name":fault_tag.tag_address,
                        "des": "Communation Break"})
            return data                          
        response =(json.loads(kepware_request.text))
        if response['readResults'][0]['v'] == True and fault_tag.tag_address not in active_fault_array:
            active_fault_array.append(fault_tag.tag_address)
            data.append({"name":fault_tag.tag_address,
                    "des": fault_tag.tag_description})
            
        elif response['readResults'][0]['v'] == False and fault_tag.tag_address in active_fault_array:
            active_fault_array.remove(fault_tag.tag_address)

           
    
                

    return data



# @register.simple_tag
# def get_facilities():
#     return PlantFaci.objects.filter(active=True,starttime__date=datetime.datetime.now().date()).order_by("-id")[:5]

# @register.simple_tag
# def get_booths():
#     booths = Booths.objects.all()

#     # context['users'] = Robot.objects.all().exclude(booth__id=request.booth.id)

#     # for booth in booths:
#     #     robot = Robot.objects.filter(booth=booth)
#     #     print(robot)


#     return booths
  
# @register.simple_tag
# def get_robot();
#     for robot in Robot['obj']:
#         data = robot.Robot.all():
#         print(data)
  
#     return robot


# @register.simple_tag(takes_context = True)
# def chats(context, **kwargs):
#     user = kwargs['user']
#     print(user)
#     notifications = [ ]
#     threads = Thread.objects.by_user(user)
#     users = User.objects.all().exclude(username =user)
#     context['obj'] = Thread.objects.by_user(user)
#     print(context['obj'])
#     for messages in context['obj']:
#         for data in messages.chatmessage_set.all().exclude(user=user).order_by("-timestamp"):
#             print(data)
#             notifications.append({
#                 "message":data.message,
#                 "user":data.user.username,
#                 "img":data.user.userprofile.profile_photo,
#                 "time": data.timestamp.strftime('%H:%M'),
#                 "status":data.user.userprofile.logged_in,
#                 "first_name": data.user.first_name,
#                 "last_name":data.user.last_name
#             },)
#             break
#     return notifications
    