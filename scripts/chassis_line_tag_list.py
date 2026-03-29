from configuration.models import EquipmentList
import os
import pandas as pd
import csv
from django.core.files import File
from configuration.models import EquipTagsList, ProjectName, FacilityName


def run():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_csv_file = BASE_DIR+'/db_data_csv/chassis_line_tag_list.csv'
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
            # print(dict_of_lists['equip_id'][i])
        
            # if dict_of_lists['facility_name'][i] == 'CL_PRETREATMENT': 
            p = EquipTagsList(
                tag_address = dict_of_lists['tag_address'][i],
                tag_description = dict_of_lists['tag_description'][i],
                data_type=dict_of_lists['data_type'][i],
                status_type = dict_of_lists['status_type'][i],
                # status_type="Warning",
                equip_id=EquipmentList.objects.get(equip_id=dict_of_lists['equip_id'][i]),
                facility_name = FacilityName.objects.get(facility_name=dict_of_lists['facility_name'][i]),
                project_name = ProjectName.objects.get(project_name = dict_of_lists['project_name'][i]),
                status=dict_of_lists['status'][i],
                control_type=dict_of_lists['control_type'][i],
                start_stop=dict_of_lists['start_stop'][i],
                )             
            p.save() 