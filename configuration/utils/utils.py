from django.core.files.storage import FileSystemStorage
from django.apps import apps
from django.db.models import ForeignKey
from django.shortcuts import render
import csv, os
from configuration.models import EquipmentList
from qr.models import EquipmentMaintenance
import datetime
from accounts.models import UserProfile
from django.core.mail import EmailMessage


BASE_DIR1 = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def UploadFile(file_name, model_nam):
    myfile = file_name
    fs = FileSystemStorage()
    filename = fs.save(myfile.name,  myfile)
    uploaded_file_url = fs.re_path(filename)
    model_var = model_nam
    fields_get = apps.get_model(app_label='Configuration', model_name=model_var)
    with open(BASE_DIR1 + uploaded_file_url,"r") as file:
        reader = csv.reader(file, delimiter=',')
        headers = next(reader)
        fd=[]
        for field in fields_get._meta.fields:
            if field.name != 'id' and not isinstance(field, ForeignKey):
                fd.append(field.name)
            elif field.name != 'id':
                ins_model = fields_get.objects.prefetch_related(field.name)
                fd.append(ins_model)
        dict1={}
        for row_data in reader:
            for key,val in zip(fd,row_data):
                dict1.update({key : val})
            objs =fields_get(**dict1)
            objs.save()                     


def activity_mail():
    today = datetime.date.today()
    tomorrow = today + datetime.timedelta(days=1)
    tom_activity = EquipmentMaintenance.objects.filter(to_date=tomorrow)
    for tom in tom_activity:
        user_email = UserProfile.objects.get(user__username=tom.assigned_to)
        email = EmailMessage('Activity remainder for Equipment Maintenance Schedule', tom.activity_name + ' activity deadline is tomorrow' + '\n \n Thanks & Regards \n OpenSCADA Support', 'vpanda@taikishaindia.com', [user_email.email])
        email.send()
        return True
