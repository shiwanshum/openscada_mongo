from configuration.models import EquipmentList
import os
import pandas as pd
import csv
from django.shortcuts import render,  HttpResponse, HttpResponseRedirect
from PIL import Image
from django.core.files import File
from configuration.models import ProjectName


def run():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data = pd.read_csv(BASE_DIR+'/db_data_csv/project_name.csv')
    dict_of_lists = {}
    for column_name in data.columns:
        temp_list = data[column_name].tolist()
        dict_of_lists[column_name] = temp_list
    with open(BASE_DIR+'/db_data_csv/project_name.csv') as csv_file:
        reader = csv.DictReader(csv_file)
        count = 0
        for row in reader:
            count += 1
        for i in range(count):
            p = ProjectName(project_name=dict_of_lists['project_name'][i],
                            tm_no=dict_of_lists['tm_no'][i]                    
                            )             
            p.save() 