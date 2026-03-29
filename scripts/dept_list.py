import os
import pandas as pd
import csv
from accounts.models import Departments, UserLevel


def run():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data = pd.read_csv(BASE_DIR+'/db_data_csv/dept_list.csv')
    dict_of_lists = {}
    for column_name in data.columns:
        temp_list = data[column_name].tolist()
        dict_of_lists[column_name] = temp_list
    with open(BASE_DIR+'/db_data_csv/dept_list.csv') as csv_file:
        reader = csv.DictReader(csv_file)
        count = 0
        for row in reader:
            count += 1
        for i in range(count):
            p = Departments(
                            dept_name=dict_of_lists['dept_name'][i],
                            )             
            p.save()

    data1 = pd.read_csv(BASE_DIR+'/db_data_csv/level_list.csv')
    dict_of_lists1 = {}
    for column_name in data1.columns:
        temp_list1 = data1[column_name].tolist()
        dict_of_lists1[column_name] = temp_list1
    with open(BASE_DIR+'/db_data_csv/level_list.csv') as csv_file:
        reader = csv.DictReader(csv_file)
        count = 0
        for row in reader:
            count += 1
        for i in range(count):
            p = UserLevel(
                            user_level=dict_of_lists1['user_level'][i],
                            )             
            p.save()