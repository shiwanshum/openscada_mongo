from django.shortcuts import render , HttpResponse
from oee.models import oee
import json, datetime
from django.db.models import Count,Avg
from django.contrib.auth.decorators import login_required

#print("abc"+20)
# Create your views here.
@login_required(login_url='/login/')
def PlantReport(request):
    context = {}
    try:
       
        yesterday = datetime.datetime.now()-datetime.timedelta(days=1)

        last_week = datetime.datetime.now()-datetime.timedelta(days=7)
        last_month = datetime.datetime.now()-datetime.timedelta(days=30)
        print (last_week)
        try:
            query = oee.objects.filter(date__date=yesterday.date())
            
            if query.exists():
                
                query = query
            else:
                query = query = oee.objects.all()[:1]
                
        except:
            context['message']="No Data Available"

            
        
        # Planned_Time_yesterday = query.values('avb_planned_time').annotate(Avg('avb_planned_time'))["avg"]
        # -------------Yesterday--------------------------------
        Planned_Time_yesterday = query.aggregate(avg = Avg('avb_planned_time'))["avg"]
        Breakdown_Time_yesterday = query.aggregate(avg = Avg('avb_breakdown_time'))["avg"]
        Stop_Time_yesterday = query.aggregate(avg = Avg('avb_stop_time'))["avg"]
        Run_Time_yesterday = query.aggregate(avg = Avg('avb_runt_time'))["avg"]
        QC_Good_count_yesterday = query.aggregate(avg = Avg('qc_good_count'))["avg"]
        QC_Total_count_yesterday = query.aggregate(avg = Avg('qc_total_count'))["avg"]
        Per_Ideal_Cyle_yesterday = query.aggregate(avg = Avg('per_ideal_cycle'))["avg"]
        table_yesterday = oee.objects.all()[:1]
        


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


        try:
            query_1=oee.objects.filter(date__day__gte=last_week.day, date__month__gte=last_week.month, date__year__gte=last_week.year,)
            
            if query_1.exists():
                
                query_1 = query_1
            else:
                query_1 = oee.objects.all()[:1]
                
        except:
            context['message']="No Data Available"


        #-------------Yesterday---------------------------------

        #-------------Last Week---------------------------------
        Planned_Time_last_week = query_1.aggregate(avg = Avg('avb_planned_time'))["avg"]
        Breakdown_Time_last_week = query_1.aggregate(avg = Avg('avb_breakdown_time'))["avg"]
        Stop_Time_last_week = query_1.aggregate(avg = Avg('avb_stop_time'))["avg"]
        Run_Time_last_week = query_1.aggregate(avg = Avg('avb_runt_time'))["avg"]
        QC_Good_count_last_week = query_1.aggregate(avg = Avg('qc_good_count'))["avg"]
        QC_Total_count_last_week = query_1.aggregate(avg = Avg('qc_total_count'))["avg"]
        Per_Ideal_Cyle_last_week = query_1.aggregate(avg = Avg('per_ideal_cycle'))["avg"]
        table_last_week = oee.objects.all()[:1]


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
        try:
            query_2= oee.objects.filter(date__day__gte=last_month.day, date__month__gte=last_month.month, date__year__gte=last_month.year)
            
            if query_2.exists():
                
                query_2 = query_2
            else:
                query_2 = oee.objects.all()[:1]
                
        except:
            context['message']="No Data Available"

        Planned_Time_last_month = query_2.aggregate(avg = Avg('avb_planned_time'))["avg"]
        Breakdown_Time_last_month = query_2.aggregate(avg = Avg('avb_breakdown_time'))["avg"]
        Stop_Time_last_month = query_2.aggregate(avg = Avg('avb_stop_time'))["avg"]
        Run_Time_last_month = query_2.aggregate(avg = Avg('avb_runt_time'))["avg"]
        QC_Good_count_last_month = query_2.aggregate(avg = Avg('qc_good_count'))["avg"]
        QC_Total_count_last_month = query_2.aggregate(avg = Avg('qc_total_count'))["avg"]
        Per_Ideal_Cyle_last_month = query_2.aggregate(avg = Avg('per_ideal_cycle'))["avg"]
        table_last_month = oee.objects.all()[:1]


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
    except:
        context['message']="No Data Available"
    

    return render(request, "Oee/oee.html" , context)

   
