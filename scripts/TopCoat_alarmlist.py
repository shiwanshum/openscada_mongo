import os
import pandas as pd
import csv
from django.core.files import File
from configuration.models import AlarmList, ProjectName, FacilityName,EquipmentList


def run():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_csv_file = BASE_DIR+'/db_data_csv/top_coat_line_alarm_list.csv'
    data = pd.read_csv(input_csv_file)
    dict_of_lists = {}
    for column_name in data.columns:
        temp_list = data[column_name].tolist()
        dict_of_lists[column_name] = temp_list
    # print(dict_of_lists)
    with open(input_csv_file) as csv_file:
        reader = csv.DictReader(csv_file)
        count = 0
        for row in reader:
            count += 1
        for i in range(count):
            # print(EquipmentList.objects.get(equip_id=dict_of_lists['equip_id'][i]))
            p = AlarmList(
                alarm_type = "warning",
                tag_address = dict_of_lists['tag_address'][i],
                alarm_text = dict_of_lists['alarm_text'][i],
                facility_name = FacilityName.objects.get(facility_name=dict_of_lists['facility_name'][i]),
                equip_id=EquipmentList.objects.get(equip_id=dict_of_lists['equip_id'][i]),
                priority = "P1",
                project_name = ProjectName.objects.get(project_name = dict_of_lists['project_name'][i]),
                )             
            p.save() 