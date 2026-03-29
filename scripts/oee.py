import os
import pandas as pd
import csv
from django.shortcuts import render,  HttpResponse, HttpResponseRedirect
from PIL import Image
from django.core.files import File
from oee.models import  oee
import random
import datetime

def run():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data = pd.read_csv(BASE_DIR+'/db_data_csv/oee.csv')
    dict_of_lists = {}
    for column_name in data.columns:
        temp_list = data[column_name].tolist()
        dict_of_lists[column_name] = temp_list
    with open(BASE_DIR+'/db_data_csv/oee.csv') as csv_file:
        reader = csv.DictReader(csv_file)
        count = 0
        for row in reader:
            count += 1
        for i in range(count):
            o=oee (
                    avb_breakdown_time=dict_of_lists['avb_breakdown_time'][i],
                    avb_stop_time=dict_of_lists['avb_stop_time'][i] ,                 
                    avb_runt_time=dict_of_lists['avb_runt_time'][i],
                    per_ideal_cycle=dict_of_lists['per_ideal_cycle'][i],
            )
                    
                    
        
            o.save()

            