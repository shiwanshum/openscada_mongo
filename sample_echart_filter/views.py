from django.shortcuts import render
from .forms import Filter
from pretreatment_data.models import pus_111
from pretreatment_data.models import puc_111
from django.contrib.auth.models import User
from .filters import Pus111Filter
from django.views.decorators.csrf import csrf_exempt
import json
# import pythoncom
# import win32com.client
from django.http import JsonResponse
from django.core import serializers
from django.db.models import Avg
import paho.mqtt.client as mqtt
import ssl
from pypozyx import *
from django.views import View
import paho.mqtt.subscribe as subscribe
import requests

# Create your views here.

def echartSample(request):
    Filterform = Filter()
    data = pus_111.objects.all().order_by('id')
    if request.method == "POST":
        selected_fromdate = request.POST.get('FromDate' or None)
        selected_todate = request.POST.get('ToDate' or None)
        selected_parameter = request.POST.get('Parameter' or None)
        print(selected_fromdate)
    context={
        "filterform": Filterform,
        "data": data
    }
    return render(request, "sample_echart/sample_echart.html", context)


# def search(request):
#     user_list = pus_111.objects.all()
#     user_filter = Pus111Filter(request.GET, queryset= user_list)
#     return render(request, 'sample_echart/filter.html', {'filter': user_filter})

@csrf_exempt
def get_data(request, *args, **kwargs):
    # if request.method == "POST":
    zone =  request.POST.get('zone')
    if zone == "Zone1":

        dump = serializers.serialize('json',pus_111.objects.all())
        temperature = [d["fields"]['temperature'] for d in json.loads(dump)]
        frequency = [d["fields"]['frequency'] for d in json.loads(dump)]
        current = [d["fields"]['current'] for d in json.loads(dump)]
        vibration = [d["fields"]['vibration'] for d in json.loads(dump)]
        date = [d["fields"]['date'] for d in json.loads(dump)]
        equipid = [d["fields"]['equip_id'] for d in json.loads(dump)]

        avgtemp = pus_111.objects.all().aggregate(avg = Avg('temperature'))['avg']

        avgfreq = pus_111.objects.all().aggregate(avg =Avg('frequency'))['avg']
        avgvib = pus_111.objects.all().aggregate(avg =Avg('vibration'))['avg']
        avgcurr = pus_111.objects.all().aggregate(avg =Avg('current'))['avg']





        qs_data= temperature
        qs_labels= date


        output_data = {
            "temperature": temperature,
            "date": date,
            "vibration": vibration,
            "frequency": frequency,
            "current": current,
            "avgtemp":avgtemp,
            "avgfreq":avgfreq,
            "avgvib":avgvib,
            "avgcurr":avgcurr,
            "equipid":equipid,






                       }








        return JsonResponse(output_data)
    else:

        dump = serializers.serialize('json',puc_111.objects.all())

        temperature = [d["fields"]['temperature'] for d in json.loads(dump)]
        frequency = [d["fields"]['frequency'] for d in json.loads(dump)]
        current = [d["fields"]['current'] for d in json.loads(dump)]
        vibration = [d["fields"]['vibration'] for d in json.loads(dump)]
        date = [d["fields"]['date'] for d in json.loads(dump)]
        equipid = [d["fields"]['equip_id'] for d in json.loads(dump)]

        avgtemp = pus_111.objects.all().aggregate(avg = Avg('temperature'))['avg']

        avgfreq = pus_111.objects.all().aggregate(avg =Avg('frequency'))['avg']
        avgvib = pus_111.objects.all().aggregate(avg =Avg('vibration'))['avg']
        avgcurr = pus_111.objects.all().aggregate(avg =Avg('current'))['avg']





        qs_data= temperature
        qs_labels= date


        output_data = {
            "temperature": temperature,
            "date": date,
            "vibration": vibration,
            "frequency": frequency,
            "current": current,
            "avgtemp":avgtemp,
            "avgfreq":avgfreq,
            "avgvib":avgvib,
            "avgcurr":avgcurr,
            "equipid":equipid,






                       }








        return JsonResponse(output_data)

@csrf_exempt
def zonecheck(request):
    return render(request,"sample_echart/zonechart.html")



def pozyx(request):
    return render(request,"sample_echart/pozyx.html")

host = "localhost"
port = 1883
topic = "tagsLive"


def pozyx_data(request):

    msg = subscribe.simple("tagsLive", hostname="localhost")

    print("%s %s" % (msg.topic, msg.payload))
    data = msg.payload
    print("vijenderrrrrrrrrrrrrrrrrrrr" , data)

    return JsonResponse(json.loads(data))
@csrf_exempt
def graco(request):
    if request.method == "POST":
        request.body()
        print(request.body)
        check = requests.post('https://192.160.1.246:39320/iotgateway/write/')
        print(check)



    return JsonResponse({"test": "test"})








# def pozyx_data(request):
#     def on_connect(client, userdata, flags, rc):
#         print(mqtt.connack_string(rc))
#     # callback triggered by a new Pozyx data packet
#
#     def on_message(client, userdata, msg):
#         # print("Positioning update:", msg.payload.decode())
#         payload1 = msg.payload.decode()
#         print(payload1)
#
#         c = {
#         'test':payload
#         }
#
#         return JsonResponse(c)
#
#
#     # def on_subscribe(client, userdata, mid, granted_qos):
#     #     print("Subscribed to topic!")
#     client = mqtt.Client()
#     # set callbacks
#     client.on_connect = on_connect
#     client.on_message = on_message
#     # client.on_subscribe = on_subscribe
#     client.connect(host, port=port)
#     client.subscribe(topic)
#     client.loop_forever()
#     # client.loop_stop()
#
#     # works blocking, other, non-blocking, clients are available too.
#     # client.loop_forever()
#     # c = {
#     #     'test':'hello iygifififfiifiufuiggygig'
#     # }
#     # return JsonResponse(c)
#     c = {
#         'test':'tuftididuddd'
#     }
#
#     return JsonResponse(c)

def test_data(request):
    def printPublishPosition(self, position):
        """Prints the Pozyx's position and possibly sends it as a OSC packet"""
        network_id = self.remote_id
        if network_id is None:
            network_id = 0
        print("POS ID {}, x(mm): {pos.x} y(mm): {pos.y} z(mm): {pos.z}".format(
            "0x%0.4x" % network_id, pos=position))
        if self.osc_udp_client is not None:
            self.osc_udp_client.send_message(
                "/position", [network_id, int(position.x), int(position.y), int(position.z)])

    return JsonResponse({"test": "test"})
