from configuration.models import EquipmentList
import os
import pandas as pd
import csv
from django.shortcuts import render,  HttpResponse, HttpResponseRedirect
from PIL import Image
from django.core.files import File
from configuration.models import FacilityName, ProjectName


def run():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data = pd.read_csv(BASE_DIR+'/db_data_csv/facilityname.csv')
    dict_of_lists = {}
    for column_name in data.columns:
        temp_list = data[column_name].tolist()
        dict_of_lists[column_name] = temp_list
    # print(dict_of_lists['ip_address'])
    with open(BASE_DIR+'/db_data_csv/facilityname.csv') as csv_file:
        reader = csv.DictReader(csv_file)
        count = 0
        for row in reader:
            count += 1
        for i in range(count):
            p = FacilityName(
                            facility_name=dict_of_lists['facility_name'][i],
                            ip_address=dict_of_lists['ip_address'][i],
                            remote_network=dict_of_lists['remote_network'][i],
                            project_name= ProjectName.objects.get(project_name= dict_of_lists['project_name'][i]),
                            )             
            p.save() 