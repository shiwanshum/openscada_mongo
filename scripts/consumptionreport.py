from pandas import DataFrame
import pandas as pd
import requests, json, threading, datetime
# from openpyxl import load_workbook
from reports.models import consumptionReport
from openpyxl import load_workbook
from openpyxl.styles import Border, Side, Alignment
from django.conf import settings
from django.core.mail import EmailMessage
from accounts.models import UserProfile
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
def run():
    now = datetime.datetime.now()
    if now.time().hour == 17 and now.time().hour == 00:
        panel_list = ['PLA','PLB','PLC','CONVEYOR']
        report_datas = consumptionReport.objects.filter(line_name__in=panel_list)
        s_no=[]
        no=[]
        water_daily =[]
        water_weekly =[]
        water_monthly=[]
        water_yearly=[]
        gas_daily=[]
        gas_weekly=[]
        gas_monthly=[]
        gas_yearly=[]
        electricity_daily=[]
        electricity_weekly=[]
        electricity_monthly=[]
        electricity_yearly=[]
        panel_name=[]
        sno=1
        len_arg=None
        len_arg = len(report_datas)
        resp1=[]
        for report_data in range(len_arg):
            s_no.append(sno)
            rep_str = "ids="+report_datas[report_data].water_daily+"&ids="+report_datas[report_data].water_weekly+"&ids="+report_datas[report_data].water_monthly+"&ids="+report_datas[report_data].water_yearly+"&ids="+report_datas[report_data].gas_daily+"&ids="+report_datas[report_data].gas_weekly+"&ids="+report_datas[report_data].gas_monthly+"&ids="+report_datas[report_data].gas_yearly+"&ids="+report_datas[report_data].electricity_daily+"&ids="+report_datas[report_data].electricity_weekly+"&ids="+report_datas[report_data].electricity_monthly+"&ids="+report_datas[report_data].electricity_yearly
            kep_request = requests.get("http://192.168.1.253:39320/iotgateway/read/?"+rep_str, verify=False, timeout=0.25)
            response = json.loads(kep_request.text)
            resp1.append(response['readResults'])
            no.append(report_datas[report_data].line_name)
            panel_name.append(report_datas[report_data].panel_name)
            sno+=1
        
        resp_len_arg=None
        resp_len_arg = len(resp1)
        for report_data1 in range(resp_len_arg):
            water_daily.append(resp1[report_data1][0]['v'])
            water_weekly.append(resp1[report_data1][1]['v'])
            water_monthly.append(resp1[report_data1][2]['v'])
            water_yearly.append(resp1[report_data1][3]['v'])
            gas_daily.append(resp1[report_data1][4]['v'])
            gas_weekly.append(resp1[report_data1][5]['v'])
            gas_monthly.append(resp1[report_data1][6]['v'])
            gas_yearly.append(resp1[report_data1][7]['v'])
            electricity_daily.append(resp1[report_data1][8]['v'])
            electricity_weekly.append(resp1[report_data1][9]['v'])
            electricity_monthly.append(resp1[report_data1][10]['v'])
            electricity_yearly.append(resp1[report_data1][11]['v'])

        writer = pd.ExcelWriter('Automated_report.xlsx', engine='openpyxl')
        book = load_workbook('db_data_csv/con_report.xlsx',data_only=True)
        sheet = book['Calculation']
        book.save('Automated_report.xlsx')
        writer.book = book
        writer.sheets = dict((ws.title, ws) for ws in book.worksheets)
        df = DataFrame({'s_no':s_no,
                        'no':no,
                        'panel_name':panel_name,
                        'water_daily':water_daily,
                        'water_weekly':water_weekly,
                        'water_monthly':water_monthly,
                        'water_yearly':water_yearly,
                        'gas_daily':gas_daily,
                        'gas_weekly':gas_weekly,
                        'gas_monthly':gas_monthly,
                        'gas_yearly':gas_yearly,
                        'electricity_daily':electricity_daily,
                        'electricity_weekly':electricity_weekly,
                        'electricity_monthly':electricity_monthly,
                        'electricity_yearly':electricity_yearly,
                        })
        df = df.style.set_properties(**{
            'font-size': '14pt',
            'border-style':'solid',
            'border-width':'1px',
            'text-align': 'justify'
        })
        df.to_excel(writer,sheet_name='Calculation',startrow=7,startcol=1,index=False, header=False)
        writer.save()
        subject = 'Consumption Report of Date ' + now.date()
        body = 'Hello, \n Please find the attached daily consumption report of EKI. \n \n Thanks  \n i-Tips Support'
        sender = settings.EMAIL_HOST_USER
        receivers = []
        for user in UserProfile.objects.filter(level__user_level = 'level_1'):
            if user.email:
                receivers.append(user.email)
        reciever = receivers 
        email = EmailMessage(subject, body, sender, reciever)
        email.attach_file('Automated_report.xlsx')
        email.send()

    threading.Timer(60, run).start()