import psycopg2
import time,threading
import datetime, requests
from qr.models import EquipmentMaintenance
import json
from alert.tasks import send_email, send_sms
from django.core.exceptions import ObjectDoesNotExist
from  accounts.models import UserProfile
from accounts.utils import send_sms_to_client

def run():
    today = datetime.date.today()
    tomorrow = today + datetime.timedelta(days=1)
    tom_activity = EquipmentMaintenance.objects.filter(to_date=tomorrow)
    for tom in tom_activity:
        user_email = UserProfile.objects.get(user__username=tom.assigned_to)
        body = "Maintenance of "+tom.equip_id.equip_name+"is assisgned to you on "+tom.created.date()
        send_sms_to_client(body, user_email.phone)
        send_email.delay(tom.activity_name, [user_email.user.email], activit=True)
        # send_sms.delay(tom.activity_name, [user_email.phone], activit=True)
        return True     

    