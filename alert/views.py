from django.shortcuts import render
from django.http import JsonResponse ,Http404
from alert.models import Alert
from configuration.models import EquipTagsList
from rest_framework.views import APIView
from rest_framework.response import Response 
from rest_framework import viewsets
from django.shortcuts import render, HttpResponse, HttpResponseRedirect
from alert.serializers import AlertSerializer
from rest_framework.renderers import JSONRenderer
from django.views.decorators.csrf import csrf_exempt

# Create your views here.


def post(request):
    
    print(request.POST)
    tag = EquipTagsList.objects.get(tag_description=request.POST.get('tag_description'))
    
    
    print(tag)

    if tag:
            print("not mee")
            try:
                print("try")
                alert_data=Alert.objects.get(tag_address=tag)
                
                if request.POST.get('checkbox')=='false':
                    print(request.POST.get('checkbox'))
                    print("delete")
                    alert_data.delete()
                   
                else:
                    
                    print("else")
                    alert_data.min_value = request.POST.get('min_value')
                    alert_data.max_value =request.POST.get('max_value')
                    print(request.POST.get('max_value'))
                    if request.POST.get('min_value') == None:
                        print("delete2")
                        alert_data.delete()
                        return HttpResponseRedirect("/")
                    else:    
                        print("else2")  
                        if request.POST.get('sms') == 'true':
                            alert_data.sms = True
                        else:
                            alert_data.sms = False
                        alert_data.sms_level=request.POST.get('sms_level')
                        if request.POST.get('email') == 'true':
                            alert_data.email = True
                        else:
                            alert_data.email = False    
                        alert_data.email_level=request.POST.get('email_level')
                        if request.POST.get('push') == 'true':
                            alert_data.push = True
                        else:
                            alert_data.push = False    
                        alert_data.save()
                        # if alert_data == None:
                    #     print("delete2")
                    #     alert_data.delete()
                     
                    
               

                
            except:
                 

                    print("mee")
                    # tag = EquipTagsList.objects.get(tag_description=request.POST.get('tag_description'))
                    alert_data=Alert()
                    alert_data.tag_address=tag
                    alert_data.tag_description=tag.tag_description
                    alert_data.min_value = request.POST.get('min_value')
                    alert_data.max_value =request.POST.get('max_value')
                    print(request.POST.get('max_value'))
                    if request.POST.get('sms') == 'true':
                        alert_data.sms = True
                        alert_data.sms_level=request.POST.get('sms_level')
                    if request.POST.get('email') == 'true':
                        alert_data.email = True
                        alert_data.email_level=request.POST.get('email_level')
                    if request.POST.get('push') == 'true':
                        alert_data.push = True
                        # alert_data.push=request.POST.get('email_level')
                    alert_data.save()
        
    return JsonResponse("hii",safe=False)

class AlertData(APIView):
    def get(self,request):
        alert=Alert.objects.all()
        serializer=AlertSerializer(alert,many=True)
        return Response(serializer.data)
