from configuration.models import EquipmentList
import os
import pandas as pd
import csv
from django.shortcuts import render,  HttpResponse, HttpResponseRedirect
from PIL import Image
from django.core.files import File
from configuration.models import FacilityName, ProjectName, EquipmentList


def run():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data = pd.read_csv(BASE_DIR+'/db_data_csv/bur_equip_add.csv')
    dict_of_lists = {}
    for column_name in data.columns:
        temp_list = data[column_name].tolist()
        dict_of_lists[column_name] = temp_list
    with open(BASE_DIR+'/db_data_csv/bur_equip_add.csv') as csv_file:
        reader = csv.DictReader(csv_file)
        count = 0
        for row in reader:
            count += 1
        for i in range(count):
            # print(dict_of_lists['facility_name'][i])
            p = EquipmentList(

                            equip_id=dict_of_lists['equip_id'][i],
                            equip_name=dict_of_lists['equip_name'][i],                                
                            equip_type=dict_of_lists['equip_type'][i],                                
                            des=dict_of_lists['des'][i],
                            spec=dict_of_lists['spec'][i],
                            acc=dict_of_lists['acc'][i],                                
                            facility=FacilityName.objects.get(facility_name=dict_of_lists['facility'][i]),
                            active=dict_of_lists['active'][i],
                            analysis=dict_of_lists['analysis'][i],
                            )             
            p.save() 