import datetime
import timeit

def run():
    setup_code= """
import datetime, time
from data_logs.models import EquipmentDataLog 
from configuration.models import ProjectName 
"""
    statement = """
context = {}
now = datetime.datetime.now()
end_date_init = now - datetime.timedelta(days=1)
context['dates'] = []
context['mttr_aaray'] = []
context['mtbf_aaray'] = []
day_delta = datetime.timedelta(days=1)
context['projects'] = ProjectName.objects.all()

for i in range((now - end_date_init).days):
    print("line1", time.time())
    filter_date = (now - i*day_delta).date()
    print("line2", time.time())
    context['dates'].append(filter_date.strftime("%Y-%m-%d"))
    print("line3", time.time())
    context['total_failure_hrs_datewise'] = 0
    print("line4", time.time())
    context['total_uptime_hrs_datewise'] = 0
    print("line5", time.time())
    query =EquipmentDataLog.objects.filter(tag_address__status_type="FAULT", value=True, logged_at_date__date=filter_date).order_by("-id")
    print("line6", time.time())
    num_of_failiures = query.count()
    print("line7", time.time())
    if num_of_failiures > 0:
        print("line8", time.time())
        for i, duration_failure in enumerate(query):
            print("line9", time.time())
            if i < len(query)-1:
                print("line10", time.time())
                diff = query[i].logged_at_date.timestamp() - query[i+1].logged_at_date.timestamp()
                print("line11", time.time())
                context['total_failure_hrs_datewise'] = context['total_failure_hrs_datewise'] + diff
                print("line12", time.time())
        context['total_failure_hrs_datewise'] = round(context['total_failure_hrs_datewise']/3600, 2)
        print("line13", time.time())
        context['mttr_datewise'] = round(round(context['total_failure_hrs_datewise'], 2)/num_of_failiures, 5)
        print("line14", time.time())
        context['mttr_aaray'].append(context['mttr_datewise'])
        print("line15", time.time())
    else:
        context['mttr_aaray'].append(0.00000)
        print("line16", time.time())
    
    query_uptime = EquipmentDataLog.objects.filter(tag_address__status_type="FAULT", value=False).order_by("-id")
    print("line17", time.time())
    if query_uptime.count() > 0 and num_of_failiures > 0:
        print("line18", time.time())
        
        for i, duration_failure in enumerate(query_uptime):
            print("line19", time.time())
            if i < len(query_uptime)-1:
                print("line20", time.time())
                diff = query_uptime[i].logged_at_date.timestamp() - query_uptime[i+1].logged_at_date.timestamp()
                print("line21", time.time())
                context['total_uptime_hrs_datewise'] = context['total_uptime_hrs_datewise'] + diff
                print("line22", time.time())
        context['total_uptime_hrs_datewise'] = round(context['total_uptime_hrs_datewise']/3600, 2)
        print("line23", time.time())
        context['mtbf_datewise'] = round(round(context['total_uptime_hrs_datewise'], 2)/num_of_failiures, 5)
        print("line24", time.time())
        context['mtbf_aaray'].append(context['mttr_datewise'])
        print("line25", time.time())
    else:
        context['mtbf_aaray'].append(0.00000)
        print("line26", time.time())
print("loop ends here")
"""

    print(f"Execution time is: {timeit.timeit(setup = setup_code, stmt = statement, number = 1)}")