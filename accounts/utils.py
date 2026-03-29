from configuration.models import FacilityName, EquipTagsList
from accounts.models import *
from accounts.serializers import UserProfileSerializer 
from alert.serializers import UserLevelSerializer
from django.contrib.auth.models import User
from django.conf import settings
import requests



def get_equip_tags(fac_name, data_type):
	equip_arr = []
	equip_tags = EquipTagsList.objects.filter(facility_name=fac_name, data_type=data_type)
	for equip in equip_tags:
		equip_arr.append(equip.tag_address)

	return equip_arr


# def send_sms_to_client(body, receivers):
#     #  querystring = {
#     #     "authorization":"MC8FPN15lZXwubKd6TnOLpsqoV9rUHBIciERzJmhSWtGjfY2e3PxKVAo6mSRjIlQd7OnhD2r3H1uZMtk",
#     #     "sender_id":"TITIPS",
#     #     "message":body,
#     #     "language":"english",
#     #     "route":"p",
#     #     "numbers":receivers}
# 	url = settings.SMS_URL+"username="+settings.SMS_USER+"&pass="+settings.SMS_PASSWORD+"&senderid="+settings.SENDER_ID+"&dest_mobileno="+receivers+"&message="+body+"&response=Y"
#     result = requests.get(url, safe=False)
# 	return result

def send_sms_to_client(body, receivers):
	url =settings.SMS_URL+"username="+settings.SMS_USER+"&pass="+settings.SMS_PASSWORD+"&senderid="+settings.SENDER_ID+"&dest_mobileno="+receivers+"&message="+body+"&response=Y"
	req = requests.get(url)
	print(req)
	return req