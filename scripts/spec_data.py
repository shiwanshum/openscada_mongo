from configuration.models import EquipmentList
import os
import pandas as pd
import csv
from django.shortcuts import render,  HttpResponse, HttpResponseRedirect
from PIL import Image
from django.core.files import File
from configuration.models import FacilityName, ProjectName, EquipmentList
from PlantMimics.models import Spececdata


def run():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data = pd.read_csv(BASE_DIR+'/db_data_csv/c.csv')
    dict_of_lists = {}
    for column_name in data.columns:
        temp_list = data[column_name].tolist()
        dict_of_lists[column_name] = temp_list
    with open(BASE_DIR+'/db_data_csv/c.csv') as csv_file:
        reader = csv.DictReader(csv_file)
        count = 0
        for row in reader:
            count += 1
        for i in range(count):
            p = Spececdata(
                            equip_fac=dict_of_lists['equip_fac'][i],
                            equip_equip=dict_of_lists['equip_equip'][i],                                
                            equip_code=dict_of_lists['equip_code'][i],                                
                            equip_des=dict_of_lists['equip_des'][i],
                            equip_spec=dict_of_lists['equip_spec'][i],
                            equip_acc=dict_of_lists['equip_acc'][i],                                
                            equip_model=dict_of_lists['equip_model'][i],
                            equip_manf=dict_of_lists['equip_manf'][i],
                            equip_agent=dict_of_lists['equip_agent'][i],
                            equip_portion=dict_of_lists['equip_portion'][i],
                            equip_width=dict_of_lists['equip_width'][i],



                            equip_height=dict_of_lists['equip_height'][i],
                            equip_length=dict_of_lists['equip_length'][i],
                            equip_volume=dict_of_lists['equip_volume'][i],
                            )             
            p.save() 