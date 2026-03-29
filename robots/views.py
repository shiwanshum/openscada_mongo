from django.shortcuts import render
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from robots.models import *
# from django.views.generic.list import ListView
# Create your views here.




def robot_data(request, booth_name, robot_slug):
    context = {}
    queryset = Booths.objects.all()
    context = {'object_list': queryset }
    context['title_data'] = Robot.objects.filter(slug=robot_slug)
    context ['datas'] = RobotsCCV.objects.filter(robot__slug =robot_slug, robot__booth__slug=booth_name).order_by("id")

    if request.is_ajax():
            equip_curr = requests.get('https://192.162.2.122:39320/iotgateway/read/?ids=TSS.TSS1.AsuTrend.D346', verify=False)
            object1 =(json.loads(equip_curr.text))
            
            equip_freq = requests.get('https://192.162.2.122:39320/iotgateway/read/?ids=TSS.TSS1.AsuTrend.D342', verify=False)
            object2 =(json.loads(equip_freq.text))
        
            equip_temp = requests.get('https://192.162.2.122:39320/iotgateway/read/?ids=TSS.TSS1.AsuTrend.D354', verify=False)
            object3 =(json.loads(equip_temp.text))
            
            equip_vib = requests.get('https://192.162.2.122:39320/iotgateway/read/?ids=TSS.TSS1.AsuTrend.D350', verify=False)
            object4 =(json.loads(equip_vib.text))
            
            return JsonResponse({
                    "data1":json.dumps(round(object1['readResults'][0]['v'], 2)),
                    "data2":json.dumps(round(object2['readResults'][0]['v'], 2)),
                    "data3":json.dumps(round(object3['readResults'][0]['v'], 2)),
                    "data4":json.dumps(round(object4['readResults'][0]['v'], 2))
                    })




    return render(request,'Robots/robotest.html', context)    



# class Robotlistview(ListView):
#     queryset = Booths.objects.all() 

# def robot_list_view(requset):
#     queryset = Booths.objects.all()
#     context = {'object_list': queryset }
#     return render(request,'Robots/robot.html', context)

