import os
import pandas as pd
import csv
from django.shortcuts import render,  HttpResponse, HttpResponseRedirect
from PIL import Image
from django.core.files import File
from reports.models import consumptionReport


def run():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    with open(BASE_DIR+'/db_data_csv/UTILITY_CONSUMPDSTION_DATA.csv', mode='r') as csv_file:
        csv_reader = csv.DictReader(csv_file)
        line_count = 0
        for row in csv_reader:
            print(row)
            model_object = consumptionReport.objects.get_or_create(
                            # tag_address = row['URL'],
                            # tag_address_des = row['Des'],
                            # si_unit = row['SI'],
                            water_daily = row['water_daily'],
                            water_weekly = row['water_weekly'],
                            water_monthly = row['water_monthly'],
                            water_yearly = row['water_yearly'],
                            gas_daily = row['gas_daily'],
                            gas_weekly = row['gas_weekly'],
                            gas_monthly = row['gas_monthly'],
                            gas_yearly = row['gas_yearly'],
                            electricity_daily = row['electricity_daily'],
                            electricity_weekly = row['electricity_weekly'],
                            electricity_monthly = row['electricity_monthly'],
                            electricity_yearly = row['electricity_yearly'],
                            panel_name = row['Panel_name'],
                            line_name = row['Panel'],
                            # plc_ip_address = row['IP'],
                            kep_ip_address = row['kepware_IP'],

            )
            
              