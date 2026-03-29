from django.shortcuts import render
from .models import oee
import json, datetime
from django.db.models import Count,Avg
from django.contrib.auth.decorators import login_required
from data_logs.models import EquipmentDataLog
from configuration.models import EquipmentList, FacilityName, ProjectName
from api.filter import EquipmentDataLogFilter
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import View
from rest_framework import viewsets
from .serializer import EquipmentDataLogSerializer, TESTLogSerializer
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination
from Dashboard.views import getChartData
from django.http import JsonResponse
# Create your views here.



class GetEquipLog(viewsets.ModelViewSet):
    """
    Retrieve, update or delete a snippet instance.
    """
    serializer_class = EquipmentDataLogSerializer
    def get_queryset(self):
       return EquipmentDataLog.objects.filter(equip_id__equip_id=self.kwargs.get('pk'), tag_address__data_type="word").order_by('-id')
    # def get_object(self, pk):
    #     try:
    #         return EquipmentDataLog.objects.filter(equip_id__equip_id=pk)
    #     except EquipmentDataLog.DoesNotExist:
    #         raise Http404
    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    def get(self, request, pk, format=None):
        # queryset = self.get_queryset()
        queryset = self.filter_queryset(self.get_queryset())

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = TESTLogSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = TESTLogSerializer(queryset, many=True)
        return Response(serializer.data)
        # serializer = TESTLogSerializer(queryset, many=True)
        # return Response(serializer.data)
        

    # def retrieve(self, request, pk=None):
    #     queryset=EquipmentDataLog.objects.filter(equip_id__equip_id=pk)
    #     serializer=EquipmentDataLogSerializer(queryset, many=True)
    #     print(serializer.data)
    #     return Response(serializer.data)


def table(request):
    context = {}
    return render(request, 'Analysis/table_template.html', context)

@method_decorator(csrf_exempt, name='dispatch')
class EquipDataLog(View):
    def get(self, request):
        print("In Alarm Analysis View")
        context = {}
        # context['slug'] = slug
        # context['equipment_data'] = EquipmentList.objects.get(slug= slug)

        date = datetime.datetime.now().date()
        # qs = Analyzer.objects.all().order_by('-logged_at')
        data = EquipmentDataLogFilter({'logged_at_after': date})
        context['data'] = data.qs.order_by('-logged_at')
        print("Data from Filter",context['data'] )

        return render(request, 'Analysis/table_template.html', context)
    
    @method_decorator(csrf_exempt)
    def post(self, request):
        context = {}
        from_date = request.POST.get('from_date')
        to_date =   request.POST.get('to_date')
        data = EquipmentDataLogFilter({'logged_at_after': from_date , "logged_at_before":to_date})
        context['data'] = data.qs.order_by('-logged_at')
        return render(request, 'Analysis/table_template.html', context)


# class EquipmentDataLogViewSet(viewsets.ModelViewSet):
#     queryset = EquipmentDataLog.objects.filter(equip_id__equip_id="BSC_FAE_121")
#     print("Queryset", queryset)
#     serializer_class = EquipmentDataLogSerializer


#     @action(detail=True, methods=['get'])
#     def get_logs(self, request):
#         print("In Get Functionrhggdxhgxfdhgfdxhgdhgd")
#         queryset = data.qs.order_by('-logged_at')
#         serializer_class = self.serializer_class(queryset, many=True)
#         print("serialized data",serializer_class.data )
#         return Response(serializer_class.data)
        
    
    
    
#     @action(detail=False, methods=['post'])
#     def get_EquipmentDataLogViewSet(self, request):
#         print("In Get Function")
#         from_date = datetime.datetime.strptime(request.data.get('from_date'), '%Y-%m-%d')
#         to_date =   datetime.datetime.strptime(request.data.get('to_date'),  '%Y-%m-%d')
#         data = EquipmentDataLogFilter({'logged_at_after': from_date.date(), "logged_at_before":to_date.date()})
#         queryset = data.qs.order_by('-logged_at')
#         serializer_class = self.serializer_class(queryset, many=True)
#         print("serialized data",serializer_class.data )
#         return Response(serializer_class.data)


@login_required(login_url='/login/')
def PlantReport(request):
    context = {}
    yesterday = datetime.datetime.now()-datetime.timedelta(days=1)

    last_week = datetime.datetime.now()-datetime.timedelta(days=7)
    last_month = datetime.datetime.now()-datetime.timedelta(days=30)
    print (last_week)
    # Planned_Time_yesterday = oee.objects.filter(date__date=yesterday.date()).values('avb_planned_time').annotate(Avg('avb_planned_time'))
    #-------------Yesterday---------------------------------
    Planned_Time_yesterday = oee.objects.filter(date__date=yesterday.date()).aggregate(avg = Avg('avb_planned_time'))['avg']
    Breakdown_Time_yesterday = oee.objects.filter(date__date=yesterday.date()).aggregate(avg = Avg('avb_breakdown_time'))['avg']
    Stop_Time_yesterday = oee.objects.filter(date__date=yesterday.date()).aggregate(avg = Avg('avb_stop_time'))['avg']
    Run_Time_yesterday = oee.objects.filter(date__date=yesterday.date()).aggregate(avg = Avg('avb_runt_time'))['avg']
    QC_Good_count_yesterday = oee.objects.filter(date__date=yesterday.date()).aggregate(avg = Avg('qc_good_count'))['avg']
    QC_Total_count_yesterday = oee.objects.filter(date__date=yesterday.date()).aggregate(avg = Avg('qc_total_count'))['avg']
    Per_Ideal_Cyle_yesterday = oee.objects.filter(date__date=yesterday.date()).aggregate(avg = Avg('per_ideal_cycle'))['avg']
    table_yesterday = oee.objects.all()


    qc_yesterday = ((QC_Good_count_yesterday/QC_Total_count_yesterday)*100)
    qc_yesterday_oee = ((QC_Good_count_yesterday/QC_Total_count_yesterday))

    avb_yesterday = ((Run_Time_yesterday/Planned_Time_yesterday)*100)
    avb_yesterday_oee = ((Run_Time_yesterday/Planned_Time_yesterday))

    performance_yesterday = ((Per_Ideal_Cyle_yesterday*QC_Total_count_yesterday)/(Run_Time_yesterday*60))*100
    performance_yesterday_oee = ((Per_Ideal_Cyle_yesterday*QC_Total_count_yesterday)/(Run_Time_yesterday*60))
    oee_yesterday = (qc_yesterday_oee*avb_yesterday_oee*performance_yesterday_oee)*100


    context['qc_yesterday']= round(qc_yesterday,1)
    context['avb_yesterday']= round(avb_yesterday,1)
    context['performance_yesterday']= round(performance_yesterday,1)
    context['oee_yesterday']= round(oee_yesterday,1)
    context['yesterday']= yesterday
    context['table_yesterday']= table_yesterday





    #-------------Yesterday---------------------------------

    #-------------Last Week---------------------------------
    Planned_Time_last_week = oee.objects.filter(date__day__gte=last_week.day, date__month__gte=last_week.month, date__year__gte=last_week.year,).aggregate(avg = Avg('avb_planned_time'))['avg']
    Breakdown_Time_last_week = oee.objects.filter(date__day__gte=last_week.day, date__month__gte=last_week.month, date__year__gte=last_week.year,).aggregate(avg = Avg('avb_breakdown_time'))['avg']
    Stop_Time_last_week = oee.objects.filter(date__day__gte=last_week.day, date__month__gte=last_week.month, date__year__gte=last_week.year,).aggregate(avg = Avg('avb_stop_time'))['avg']
    Run_Time_last_week = oee.objects.filter(date__day__gte=last_week.day, date__month__gte=last_week.month, date__year__gte=last_week.year,).aggregate(avg = Avg('avb_runt_time'))['avg']
    QC_Good_count_last_week = oee.objects.filter(date__day__gte=last_week.day, date__month__gte=last_week.month, date__year__gte=last_week.year,).aggregate(avg = Avg('qc_good_count'))['avg']
    QC_Total_count_last_week = oee.objects.filter(date__day__gte=last_week.day, date__month__gte=last_week.month, date__year__gte=last_week.year,).aggregate(avg = Avg('qc_total_count'))['avg']
    Per_Ideal_Cyle_last_week = oee.objects.filter(date__day__gte=last_week.day, date__month__gte=last_week.month, date__year__gte=last_week.year,).aggregate(avg = Avg('per_ideal_cycle'))['avg']
    table_last_week = oee.objects.filter(date__day__gte=last_week.day, date__month__gte=last_week.month, date__year__gte=last_week.year,)


    qc_last_week = ((QC_Good_count_last_week/QC_Total_count_last_week)*100)
    qc_last_week_oee = ((QC_Good_count_last_week/QC_Total_count_last_week))

    avb_last_week = ((Run_Time_last_week/Planned_Time_last_week)*100)
    avb_last_week_oee = ((Run_Time_last_week/Planned_Time_last_week))

    performance_last_week = ((Per_Ideal_Cyle_last_week*QC_Total_count_last_week)/(Run_Time_last_week*60))*100
    performance_last_week_oee = ((Per_Ideal_Cyle_last_week*QC_Total_count_last_week)/(Run_Time_last_week*60))

    oee_last_week = (qc_last_week_oee*avb_last_week_oee*performance_last_week_oee)*100



    context['qc_last_week']= round(qc_last_week,1)
    context['avb_last_week']= round(avb_last_week,1)
    context['performance_last_week']= round(performance_last_week,1)
    context['oee_last_week']= round(oee_last_week,1)
    context['last_week']= last_week
    context['last_month']= last_month
    context['table_last_week']= table_last_week





    #-------------Last Week---------------------------------

    #-------------Last Month---------------------------------
    Planned_Time_last_month = oee.objects.filter(date__day__gte=last_month.day, date__month__gte=last_month.month, date__year__gte=last_month.year).aggregate(avg = Avg('avb_planned_time'))['avg']
    Breakdown_Time_last_month = oee.objects.filter(date__day__gte=last_month.day, date__month__gte=last_month.month, date__year__gte=last_month.year).aggregate(avg = Avg('avb_breakdown_time'))['avg']
    Stop_Time_last_month = oee.objects.filter(date__day__gte=last_month.day, date__month__gte=last_month.month, date__year__gte=last_month.year).aggregate(avg = Avg('avb_stop_time'))['avg']
    Run_Time_last_month = oee.objects.filter(date__day__gte=last_month.day, date__month__gte=last_month.month, date__year__gte=last_month.year).aggregate(avg = Avg('avb_runt_time'))['avg']
    QC_Good_count_last_month = oee.objects.filter(date__day__gte=last_month.day, date__month__gte=last_month.month, date__year__gte=last_month.year).aggregate(avg = Avg('qc_good_count'))['avg']
    QC_Total_count_last_month = oee.objects.filter(date__day__gte=last_month.day, date__month__gte=last_month.month, date__year__gte=last_month.year).aggregate(avg = Avg('qc_total_count'))['avg']
    Per_Ideal_Cyle_last_month = oee.objects.filter(date__day__gte=last_month.day, date__month__gte=last_month.month, date__year__gte=last_month.year).aggregate(avg = Avg('per_ideal_cycle'))['avg']
    table_last_month = oee.objects.filter(date__day__gte=last_month.day, date__month__gte=last_month.month, date__year__gte=last_month.year)


    qc_last_month = ((QC_Good_count_last_month/QC_Total_count_last_month)*100)
    qc_last_month_oee = ((QC_Good_count_last_month/QC_Total_count_last_month))

    avb_last_month = ((Run_Time_last_month/Planned_Time_last_month)*100)
    avb_last_month_oee = ((Run_Time_last_month/Planned_Time_last_month))

    performance_last_month = ((Per_Ideal_Cyle_last_month*QC_Total_count_last_month)/(Run_Time_last_month*60))*100
    performance_last_month_oee = ((Per_Ideal_Cyle_last_month*QC_Total_count_last_month)/(Run_Time_last_month*60))
    oee_last_month = (qc_last_month_oee*avb_last_month_oee*performance_last_month_oee)*100



    context['qc_last_month']= round(qc_last_month,1)
    context['avb_last_month']= round(avb_last_month,1)
    context['performance_last_month']= round(performance_last_month,1)
    context['oee_last_month']= round(oee_last_month,1)
    context['table_last_month']= table_last_month

    return render(request, "Reports/plantreport.html" , context)



def Equipanalysis(request , slug):
    context ={}
    context['slug'] = slug
    context['equipment_data'] = EquipmentList.objects.get(slug= slug)
    return render(request, 'Analysis/analysis.html', context)
@csrf_exempt
def PlantFloatTagAnalysis(request):
    context ={}
    context['projects'] = ProjectName.objects.all()
    if request.method == "POST":
        if request.POST.getlist('tag_ids[]') and request.POST.get('startdate') and request.POST.get('enddate'):
            ChartDatas=getChartData(request.POST.getlist('tag_ids[]'),request.POST.get('startdate'),request.POST.get('enddate')) 
        elif request.POST.getlist('tag_ids[]'):
            ChartDatas=getChartData(request.POST.getlist('tag_ids[]'),startdate=None,enddate=None) 
        ChartData= json.loads(ChartDatas.content)
        return JsonResponse(ChartData, safe=False)
    return render(request, 'Analysis/plant_analysis.html', context)    




@csrf_exempt
def PlantBoolTagAnalysis(request):
    context ={}
    context['projects'] = ProjectName.objects.all()
    if request.method == "POST":
        if request.POST.getlist('tag_ids[]') and request.POST.get('startdate') and request.POST.get('enddate'):
            ChartDatas=getChartData(request.POST.getlist('tag_ids[]'),request.POST.get('startdate'),request.POST.get('enddate')) 
        elif request.POST.getlist('tag_ids[]'):
            ChartDatas=getChartData(request.POST.getlist('tag_ids[]'),startdate=None,enddate=None) 
        ChartData= json.loads(ChartDatas.content)
        return JsonResponse(ChartData, safe=False)
    return render(request, 'Analysis/digital_analysis.html', context)




















    
