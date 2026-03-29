from Trends.models import Trends
import os
import pandas as pd
import csv
from django.shortcuts import render,  HttpResponse, HttpResponseRedirect
from PIL import Image
from django.core.files import File
from configuration.models import FacilityName, ProjectName, EquipmentList


def run():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data = pd.read_csv(BASE_DIR+'/db_data_csv/trends.csv')
    dict_of_lists = {}
    for column_name in data.columns:
        temp_list = data[column_name].tolist()
        dict_of_lists[column_name] = temp_list
    print(dict_of_lists)
    with open(BASE_DIR+'/db_data_csv/trends.csv') as csv_file:
        reader = csv.DictReader(csv_file)
        count = 0
        for row in reader:
            count += 1
        print(count)    
        for i in range(count):
            p = Trends(fac_name=dict_of_lists['fac_name'][i],
                       fac_tag_name=dict_of_lists['fac_tag_name'][i],                                
                       fac_tag_add=dict_of_lists['fac_tag_add'][i],                                
                                       )             
            p.save() 