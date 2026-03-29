from django.core.exceptions import ObjectDoesNotExist
import datetime, json, calendar
from reports.models import shiftsTable
from data_logs.models import EquipmentDataLog, ExportReportLogs
from django.db.models import Q
from data_logs.serializers import EquipmentDataLogSerializer
from django.http import FileResponse, HttpResponse
from rest_framework import status, mixins, viewsets
from rest_framework.response import Response
from datetime import timedelta, date
from django.utils.decorators import method_decorator
from rest_framework import viewsets
from rest_framework.decorators import action, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from pandas import DataFrame
import pandas as pd
import requests, json
from openpyxl import load_workbook
from openpyxl.styles import Border, Side, Alignment
import urllib3
import datetime, os
from wsgiref.util import FileWrapper
import urllib, mimetypes
from io import BytesIO
import math
from configuration.models import EquipTagsList

tags={  
    "gas_tags" :['OEE_BFL_111_D8148_TOTAL', 'OTC_BFP_101_D8148_TOTAL', 'OTT_BFP_101_D8148_TOTAL','OPC_BFP_101_D8148_TOTAL','PXC_HWG_002_D8168_TOTAL','PXE_HWG_001_D8168_TOTAL'],
    "electricity_pla_tags" : ['PXC_UTI_111_D8110_KWH','OPC_UTI_111_D8120_KWH','BTC_UTI_111_D8010_KWH','SSC_UTI_111_D8610_KWH','AXC_UTI_111_D8410_KWH','OTC_UTI_111_D8120_KWH'],
    "electricity_plb_tags" : ['BTT_UTI_111_D8010_KWH','STT_UTI_111_D8610_KWH','ATT_UTI_111_D8410_KWH','OTT_UTI_111_D8120_KWH'],
    # "electricity_plb_tags" : ['PXC_PUC_162_M8019_RUNNING','PXC_PUC_162_M8018_RUNNING','PXC_PUC_161_M8017_FAULT','PXC_HWG_002_D8168_TOTAL'],
    "electricity_plc_tags" : ['PXE_UTI_111_D8110_KWH','EEE_UTI_111_D8130_KWH','EEE_UTI_111_D8450_KWH','OEE_UTI_111_D8120_KWH'],
    "conveyor_tags" : ['CNV_SYS_111_D8526_KWH','CNV_LFT_111_D8556_KWH','CNV_LFT_211_D8586_KWH'],
    "anode_tags" : ['EEE_ANS_111_D8040_I','EEE_ANS_111_D8042_I','EEE_ANS_111_D8044_I','EEE_ANS_111_D8046_I','EEE_ANS_111_D8048_I','EEE_ANS_111_D8050_I','EEE_ANS_111_D8052_I','EEE_ANS_111_D8054_I','EEE_ANS_111_D8056_I','EEE_ANS_111_D8058_I','EEE_ANS_111_D8060_I','EEE_ANS_111_D8062_I','EEE_ANS_111_D8064_I','EEE_ANS_111_D8066_I','EEE_ANS_111_D8068_I','EEE_ANS_111_D8070_I','EEE_ANS_111_D8172_I','EEE_ANS_111_D8174_I','EEE_ANS_111_D8176_I','EEE_ANS_111_D8178_I','EEE_ANS_111_D8180_I','EEE_ANS_111_D8182_I']
}        
class Report:
    def __init__(self,shifts, days, min_shift_min, max_shift_min, month, year, report_type, report_log_object):
        self.shifts = shifts
        self.days = days
        self.min_shift_min = min_shift_min
        self.max_shift_min = max_shift_min
        self.month =month
        self.year = year
        self.reportType = report_type
        self.report_log_object = report_log_object[0].id
        if self.reportType != 'anode':
            rawData = self.createRawData(tags[report_type+'_tags'])
            func = getattr(self, self.reportType+'Report')
            df = func(rawData)
        else:
            df = self.anodeReport(tags[report_type+'_tags'])
        
        self.createandUploadReport(df)


    
    
    def createRawData(self, tags):
        data_logs_start =[]
        data_logs_end =[]
        db_row = []

        for shift in self.shifts:
            s_no=1
            for day in self.days:
                data = []
                row ={}
                data.append(s_no)
                data.append(day)
                s_no += 1 
                for tag in tags:

                    try:
                        data_logs_query=EquipmentDataLog.objects.values('facility__facility_name', 'value', 'logged_at_date__date').filter(tag_address__tag_address=tag, logged_at_date__date=day, logged_at_date__hour=shift.shift_start.hour, logged_at_date__minute__range=['05','15']).distinct('facility__facility_name')
                        if data_logs_query.exists():
                            for data_set in data_logs_query:
                                data_logs_start={}
                                data_logs_start['facility__facility_name']=data_set['facility__facility_name']
                                data_logs_start['value']=data_set['value']
                                data_logs_start['logged_at_date__date']=data_set['logged_at_date__date'] 
                                data.append(data_logs_start)

                        else:
                            tag_fac=EquipTagsList.objects.get(tag_address=tag)
                            data_logs_start={}
                            data_logs_start['facility__facility_name']=tag_fac.facility_name.facility_name
                            data_logs_start['value']=" "
                            data_logs_start['logged_at_date__date']=day
                            data.append(data_logs_start)    
                    except ObjectDoesNotExist:
                        tag_fac=EquipTagsList.objects.get(tag_address=tag)
                        data_logs_start={}
                        data_logs_start['facility__facility_name']=tag_fac.facility_name.facility_name
                        data_logs_start['value']=" "
                        data_logs_start['logged_at_date__date']=day
                        data.append(data_logs_start)
                        

                    try:
                        data_logs_query=EquipmentDataLog.objects.values('facility__facility_name', 'value', 'logged_at_date__date').filter(tag_address__tag_address=tag, logged_at_date__date=day+datetime.timedelta(days=1), logged_at_date__hour=shift.shift_end.hour, logged_at_date__minute__range=['45','55']).distinct('facility__facility_name')                                         
                        if data_logs_query.exists():
                            for data_set_end in data_logs_query:
                                data_logs_end={}
                                data_logs_end['facility__facility_name']=data_set_end['facility__facility_name']
                                data_logs_end['value']=data_set_end['value']
                                data_logs_end['logged_at_date__date']=data_set_end['logged_at_date__date']

                                data.append(data_logs_end)
                        else:
                            tag_fac=EquipTagsList.objects.get(tag_address=tag)
                            data_logs_end={}
                            data_logs_end['facility__facility_name']=tag_fac.facility_name.facility_name
                            data_logs_end['value']=" "
                            data_logs_end['logged_at_date__date']=day
                            data.append(data_logs_end)
                                
                    except ObjectDoesNotExist:
                        tag_fac=EquipTagsList.objects.get(tag_address=tag)
                        data_logs_end={}
                        data_logs_end['facility__facility_name']=tag_fac.facility_name.facility_name
                        data_logs_end['value']=" "
                        data_logs_end['logged_at_date__date']=day
                        data.append(data_logs_end)
                    
                db_row.append({'data':data})

        return db_row

    def electricity_plaReport(self, db_row):
        row_to_add=[]
        for row in db_row:
            if row['data'][2]['value'] != " " and  row['data'][3]['value'] != " ":
                one_average = float(row['data'][3]['value'])-float(row['data'][2]['value'])
            else:
                    one_average = " "  

            if row['data'][4]['value'] != " " and  row['data'][5]['value'] != " ":
                two_average = float(row['data'][5]['value'])-float(row['data'][4]['value'])
            else:
                    two_average = " "

            if row['data'][6]['value'] != " " and  row['data'][7]['value'] != " ":
                three_average = float(row['data'][7]['value'])-float(row['data'][6]['value'])
            else:
                three_average = " "

            if row['data'][8]['value'] != " " and  row['data'][9]['value'] != " ":
                four_average = float(row['data'][9]['value'])-float(row['data'][8]['value'])
            else:
                four_average = " "

            if row['data'][10]['value'] != " " and  row['data'][11]['value'] != " ":
                five_average = float(row['data'][11]['value'])-float(row['data'][10]['value'])
            else:
                five_average = " "

            if row['data'][12]['value'] != " " and  row['data'][13]['value'] != " ":
                six_average = float(row['data'][13]['value'])-float(row['data'][12]['value'])
            else:
                six_average = " "

           
            row_to_add.append([row['data'][0],
                        row['data'][1],
                        row['data'][2]['value'],
                        row['data'][3]['value'],
                        one_average,
                        row['data'][4]['value'],
                        row['data'][5]['value'],
                        two_average,
                        row['data'][6]['value'],
                        row['data'][7]['value'],
                        three_average,
                        row['data'][8]['value'],
                        row['data'][9]['value'],
                        four_average,
                        row['data'][10]['value'],
                        row['data'][11]['value'],
                        five_average,
                        row['data'][12]['value'],
                        row['data'][13]['value'],
                        six_average,
              
                    ])
        df = pd.DataFrame(row_to_add)
        return df

    def electricity_plbReport(self, db_row):
        row_to_add=[]
        for row in db_row:
            if row['data'][2]['value'] != " " and  row['data'][3]['value'] != " ":
                one_average = float(row['data'][3]['value'])-float(row['data'][2]['value'])
            else:
                    one_average = " "  

            if row['data'][4]['value'] != " " and  row['data'][5]['value'] != " ":
                two_average = float(row['data'][5]['value'])-float(row['data'][4]['value'])
            else:
                    two_average = " "

            if row['data'][6]['value'] != " " and  row['data'][7]['value'] != " ":
                three_average = float(row['data'][7]['value'])-float(row['data'][6]['value'])
            else:
                three_average = " "

            if row['data'][8]['value'] != " " and  row['data'][9]['value'] != " ":
                four_average = float(row['data'][9]['value'])-float(row['data'][8]['value'])
            else:
                four_average = " "

           
            row_to_add.append([row['data'][0],
                        row['data'][1],
                        row['data'][2]['value'],
                        row['data'][3]['value'],
                        one_average,
                        row['data'][4]['value'],
                        row['data'][5]['value'],
                        two_average,
                        row['data'][6]['value'],
                        row['data'][7]['value'],
                        three_average,
                        row['data'][8]['value'],
                        row['data'][9]['value'],
                        four_average,
           
                    ])
        df = pd.DataFrame(row_to_add)
        return df

    def electricity_plcReport(self, db_row):
        row_to_add=[]
        for row in db_row:
            if row['data'][2]['value'] != " " and  row['data'][3]['value'] != " ":
                one_average = float(row['data'][3]['value'])-float(row['data'][2]['value'])
            else:
                    one_average = " "  

            if row['data'][4]['value'] != " " and  row['data'][5]['value'] != " ":
                two_average = float(row['data'][5]['value'])-float(row['data'][4]['value'])
            else:
                    two_average = " "

            if row['data'][6]['value'] != " " and  row['data'][7]['value'] != " ":
                three_average = float(row['data'][7]['value'])-float(row['data'][6]['value'])
            else:
                three_average = " "

            if row['data'][8]['value'] != " " and  row['data'][9]['value'] != " ":
                four_average = float(row['data'][9]['value'])-float(row['data'][8]['value'])
            else:
                four_average = " "

           
            row_to_add.append([row['data'][0],
                        row['data'][1],
                        row['data'][2]['value'],
                        row['data'][3]['value'],
                        one_average,
                        row['data'][4]['value'],
                        row['data'][5]['value'],
                        two_average,
                        row['data'][6]['value'],
                        row['data'][7]['value'],
                        three_average,
                        row['data'][8]['value'],
                        row['data'][9]['value'],
                        four_average,
           
                    ])
        df = pd.DataFrame(row_to_add)
        return df

    def conveyorReport(self, db_row):
        row_to_add=[]
        for row in db_row:
            if row['data'][2]['value'] != " " and  row['data'][3]['value'] != " ":
                one_average = float(row['data'][3]['value'])-float(row['data'][2]['value'])
            else:
                    one_average = " "  

            if row['data'][4]['value'] != " " and  row['data'][5]['value'] != " ":
                two_average = float(row['data'][5]['value'])-float(row['data'][4]['value'])
            else:
                    two_average = " "

            if row['data'][6]['value'] != " " and  row['data'][7]['value'] != " ":
                three_average = float(row['data'][7]['value'])-float(row['data'][6]['value'])
            else:
                three_average = " "

            

           
            row_to_add.append([row['data'][0],
                        row['data'][1],
                        row['data'][2]['value'],
                        row['data'][3]['value'],
                        one_average,
                        row['data'][4]['value'],
                        row['data'][5]['value'],
                        two_average,
                        row['data'][6]['value'],
                        row['data'][7]['value'],
                        three_average,
           
                    ])
        df = pd.DataFrame(row_to_add)
        return df
        
    def gasReport(self, db_row):
        row_to_add =[]
        for row in db_row:
            if row['data'][2]['value'] != " " and  row['data'][3]['value'] != " ":
                one_average = float(row['data'][3]['value'])-float(row['data'][2]['value'])
            else:
                    one_average = " "  

            if row['data'][4]['value'] != " " and  row['data'][5]['value'] != " ":
                two_average = float(row['data'][5]['value'])-float(row['data'][4]['value'])
            else:
                    two_average = " "

            if row['data'][6]['value'] != " " and  row['data'][7]['value'] != " ":
                three_average = float(row['data'][7]['value'])-float(row['data'][6]['value'])
            else:
                three_average = " "

            if row['data'][8]['value'] != " " and  row['data'][9]['value'] != " ":
                four_average = float(row['data'][9]['value'])-float(row['data'][8]['value'])
            else:
                four_average = " "
            if row['data'][10]['value'] != " " and  row['data'][11]['value'] != " ":
                five_average = float(row['data'][11]['value'])-float(row['data'][10]['value'])
            else:
                five_average = " "
            if row['data'][12]['value'] != " " and  row['data'][13]['value'] != " ":
                six_average = float(row['data'][13]['value'])-float(row['data'][12]['value'])
            else:
                six_average = " "        
            row_to_add.append([row['data'][0],
                        row['data'][1],
                        row['data'][2]['value'],
                        row['data'][3]['value'],
                        one_average,
                        row['data'][4]['value'],
                        row['data'][5]['value'],
                        two_average,
                        row['data'][6]['value'],
                        row['data'][7]['value'],
                        three_average,
                        row['data'][8]['value'],
                        row['data'][9]['value'],
                        four_average,
                        row['data'][10]['value'],
                        row['data'][11]['value'],
                        five_average,
                        row['data'][12]['value'],
                        row['data'][13]['value'],
                        six_average],
                        )
        df = pd.DataFrame(row_to_add)
        return df

    def WaterReport(self, db_row):
        return True

    def anodeReport(self, tags):
        db_row = []

        
        s_no=1
        for day in self.days:
            data = []
            row ={}
            data.append(s_no)
            data.append(day)
            s_no += 1 
            for tag in tags:
                try:
                    data_queryset=EquipmentDataLog.objects.values('facility__facility_name', 'value', 'logged_at_date__date').filter(tag_address__tag_address=tag, logged_at_date__date=day, logged_at_date__hour=10, logged_at_date__minute__range=['05','07']).distinct('facility__facility_name')
                    if data_queryset.exists():
                        for data_set in data_queryset:
                                data_logs_start={}
                                data_logs_start['facility__facility_name']=data_set['facility__facility_name']
                                data_logs_start['value']=data_set['value']
                                data_logs_start['logged_at_date__date']=data_set['logged_at_date__date'] 
                                data.append(data_logs_start)
                    else:
                        tag_fac=EquipTagsList.objects.get(tag_address=tag)
                        data_logs_start={}
                        data_logs_start['facility__facility_name']=tag_fac.facility_name.facility_name
                        data_logs_start['value']=""
                        data_logs_start['logged_at_date__date']=day 
                        data.append(data_logs_start)
                except ObjectDoesNotExist:
                    tag_fac=EquipTagsList.objects.get(tag_address=tag)
                    data_logs_start={}
                    data_logs_start['facility__facility_name']=tag_fac.facility_name.facility_name
                    data_logs_start['value']=""
                    data_logs_start['logged_at_date__date']=day
                    data.append(data_logs_start)
                    

                
            db_row.append({'data':data})
        row_to_add = []
        for row in db_row:
            row_to_add.append([row['data'][0],
                        row['data'][1],
                        row['data'][2]['value'],
                        row['data'][3]['value'],
                        row['data'][4]['value'],
                        row['data'][5]['value'],
                        row['data'][6]['value'],
                        row['data'][7]['value'],
                        row['data'][8]['value'],
                        row['data'][9]['value'],
                        row['data'][10]['value'],
                        row['data'][11]['value'],
                        row['data'][12]['value'],
                        row['data'][13]['value'],
                        row['data'][14]['value'],
                        row['data'][15]['value'],
                        row['data'][16]['value'],
                        row['data'][17]['value'],
                        row['data'][18]['value'],
                        row['data'][19]['value'],
                        row['data'][20]['value'],
                        row['data'][21]['value'],
                        row['data'][22]['value'],
                        row['data'][23]['value']
            ])
        df = pd.DataFrame(row_to_add)    
        return df      

    def createandUploadReport(self, df):
        writer = pd.ExcelWriter('media/uploads/reports/'+self.reportType+'_scada_daily_report.xlsx', engine='openpyxl')
        book = load_workbook('db_data_csv/scada_'+self.reportType+'_consumption_report_format.xlsx',data_only=True)
        sheet = book['Sheet1']
        book.save(self.reportType+'_scada_daily_report.xlsx')
        writer.book = book
        writer.sheets = dict((ws.title, ws) for ws in book.worksheets)
        df = df.style.set_properties(**{
            'font-size': '14pt',
            'border-style':'solid',
            'border-width':'1px',
            'text-align': 'justify'
        })
        df.to_excel(writer,sheet_name='Sheet1',startrow=5,startcol=1,index=False, header=False)
        writer.save()
        file_path = self.reportType+'_scada_daily_report.xlsx'
        file_wrapper = FileWrapper(open(file_path,'rb'))
        export_update = ExportReportLogs.objects.filter(id=self.report_log_object).update(generated_report= 'uploads/reports/'+file_path,generated_on=datetime.datetime.now())
        return True


class ReportsAPI(mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    def retrieve(self, request, *args, **kwargs):
        shifts = shiftsTable.objects.all()
        num_days = calendar.monthrange(int(request.GET.get('year')), int(request.GET.get('month')))[1]

        days = [datetime.date(int(request.GET.get('year')), int(request.GET.get('month')), day) for day in range(1, num_days+1)]

        gas_tags = ['OEE_BFL_111_D8148_TOTAL', 'OTC_BFP_101_D8148_TOTAL', 'OTT_BFP_101_D8148_TOTAL','OPC_BFP_101_D8148_TOTAL','PXC_HWG_002_D8168_TOTAL','PXE_HWG_001_D8168_TOTAL']
        electricity_pla = ['PXC_UTI_111_D8110_KWH','OPC_UTI_111_D8120_KWH','BTC_UTI_111_D8010_KWH','SSC_UTI_111_D8610_KWH','AXC_UTI_111_D8410_KWH','OTC_UTI_111_D8120_KWH']
        electricity_plb = ['BTT_UTI_111_D8010_KWH','STT_UTI_111_D8610_KWH','ATT_UTI_111_D8410_KWH','OTT_UTI_111_D8120_KWH']
        electricity_plc = ['PXE_UTI_111_D8110_KWH','EEE_UTI_111_D8130_KWH','EEE_UTI_111_D8450_KWH','OEE_UTI_111_D8120_KWH']
        anode_tags = ['EEE_ANS_111_D8040_I','EEE_ANS_111_D8042_I','EEE_ANS_111_D8044_I','EEE_ANS_111_D8046_I','EEE_ANS_111_D8048_I','EEE_ANS_111_D8050_I','EEE_ANS_111_D8052_I','EEE_ANS_111_D8054_I','EEE_ANS_111_D8056_I','EEE_ANS_111_D8058_I','EEE_ANS_111_D8060_I','EEE_ANS_111_D8062_I','EEE_ANS_111_D8064_I','EEE_ANS_111_D8066_I','EEE_ANS_111_D8068_I','EEE_ANS_111_D8070_I','EEE_ANS_111_D8172_I','EEE_ANS_111_D8174_I','EEE_ANS_111_D8176_I','EEE_ANS_111_D8178_I','EEE_ANS_111_D8180_I','EEE_ANS_111_D8182_I']
        min_shift_min='00'
        max_shift_min='30'
        report =  Report(shifts, days, min_shift_min, max_shift_min, request.GET.get('type'))
        if request.GET.get('type') == 'gas':
            tags = gas_tags
            rawData = report.createRawData(tags)
            df = report.gasReport(rawData)
        
        if request.GET.get('type') == 'electricity_pla':
            tags = electricity_pla
            rawData = report.createRawData(tags)
            df = report.electricityReportpla(rawData) 

        if request.GET.get('type') == 'electricity_plb':
            tags = electricity_plb
            rawData = report.createRawData(tags)
            df = report.electricityReportplb(rawData) 

        if request.GET.get('type') == 'electricity_plc':
            tags = electricity_plc
            rawData = report.createRawData(tags)
            df = report.electricityReportplc(rawData)         

        if request.GET.get('type') == 'anode':
            df = report.AnodeReport(anode_tags)      
        generated_file = report.createReport(df, request.GET.get('type'), request.GET.get('month'), request.GET.get('year'))
        # writer = pd.ExcelWriter('Scada_daily_report.xlsx', engine='openpyxl')
        # book = load_workbook('db_data_csv/scada_'+request.GET.get('type')+'_'+request.GET.get('month')+'_'+request.GET.get('year')+'_consumption_report_format.xlsx',data_only=True)
        # sheet = book['Sheet1']
        # book.save('Scada_daily_report.xlsx')
        # writer.book = book
        # writer.sheets = dict((ws.title, ws) for ws in book.worksheets)

        # df = df.style.set_properties(**{
        #     'font-size': '14pt',
        #     'border-style':'solid',
        #     'border-width':'1px',
        #     'text-align': 'justify'
        # })
        # df.to_excel(writer,sheet_name='Sheet1',startrow=5,startcol=1,index=False, header=False)
        # writer.save()
        # file_path = 'Scada_daily_report.xlsx'
        # file_wrapper = FileWrapper(open(file_path,'rb'))
        # file_mimetype = mimetypes.guess_type(file_path)
        # response = HttpResponse(file_wrapper)
        # response['X-Sendfile'] = file_path
        # response['Content-Length'] = os.stat(file_path).st_size
        # response['Content-Disposition'] = 'attachment; filename=%s' % str('Scada_daily_report.xlsx') 
        response = ''
        return Response(response)
    

class ExportDataLogViewSet(viewsets.ModelViewSet):
    queryset = EquipmentDataLog.objects.all().order_by('-id')
    serializer_class = EquipmentDataLogSerializer

    @action(detail=False, methods=['post'])
    def export_data_script(self,request):
        from_date=request.POST.get('from_date')
        from_date=from_date.replace('/','-')
        to_date = request.POST.get('to_date')
        to_date=to_date.replace('/','-')

        queryset = EquipmentDataLog.objects.filter(logged_at_date__gte=from_date, logged_at_date__lte=to_date,
                                                        project_name__project_name=request.POST.get('project'),
                                                        facility__facility_name=request.POST.get('facility'),
                                                        tag_address__tag_address__in=request.POST.getlist('equipment_tags[]'),
                                                        ).order_by('-id')
        
        serializer = self.serializer_class(queryset, many=True)
        # return Response(serializer.data)
        # equipment_data_serializer = self.serializer_class(queryset, many=True)
        return Response({"equipment_data":serializer.data})

