from django.shortcuts import render
from alert.models import Alert
from rest_framework.views import APIView
from rest_framework.response import Response
from alert.serializers import AlertSerializer
from django.db.models import Q
import datetime
from rest_framework import viewsets
from django.http import HttpResponse, HttpResponseRedirect
from django.core.mail import EmailMessage
from django.contrib.auth.models import User
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from accounts.models import UserProfile

import requests
# today = datetime.datetime.now().date()
# @authentication_classes((SessionAuthentication, BasicAuthentication))

url = "https://www.fast2sms.com/dev/bulk"

headers = {'cache-control': "no-cache"}

class AlertConfig(APIView):
    """
    Get Trends
    """
    authentication_classes = (SessionAuthentication, BasicAuthentication)




    def get(self, request, tag_address,format=None):
        alerts = Alert.objects.filter(tag_address__tag_address=tag_address)
        serializer = AlertSerializer(alerts, many=True)
        return Response(serializer.data)

    def post(self, request, fac_name,format=None):
        range = Alert.objects.get(id = request.POST.get('id'))
        receivers_array = []
        receivers_array_mobile = []
        level_1_users = UserProfile.objects.filter(level="level_1")
        for user in level_1_users:
            receivers_array.append(user.email,)
            receivers_array_mobile.append(user.phone,)

            
        prev_min = range.minimum
        prev_max = range.maximum
        range.notification = request.data.getlist('checks[]')
        range.save()
        serializer = AlertSerializer(range, data=request.data)
        if serializer.is_valid():
            serializer.save()
            print(request.data.get('minimum'))
            print(request.data.get('maximum'))
            
            print(request.user)
            # email = EmailMessage('OpenSCADA '+ range.name + ' Altered '+ str(datetime.datetime.now()), request.user.first_name + ' '+ request.user.last_name +' has changed range of '+range.name+ ' from  previous range( min = '+ prev_min + ' , max ='+ prev_max +' ) to new range( min = '+request.data.get("minimum")+', max = '+ request.data.get("maximum") +' ) \n \n \nThanks & Regards \n OpenSCADA Support', 'OpenSCADA Support <vpanda@taikishaindia.com>', receivers_array)
            # email.send()
            
            # numbers = ",".join(receivers_array_mobile)
            # print(numbers)
            # querystring = {"authorization":"MC8FPN15lZXwubKd6TnOLpsqoV9rUHBIciERzJmhSWtGjfY2e3PxKVAo6mSRjIlQd7OnhD2r3H1uZMtk","sender_id":"TSSSUP","message":'OpenSCADA '+ range.name + ' Altered '+ str(datetime.datetime.now()) + ' \n '+  request.user.first_name + ' '+ request.user.last_name +' has changed range of '+range.name+ ' from  previous range( min = '+ prev_min + ' , max ='+ prev_max +' ) to new range( min = '+request.data.get("minimum")+', max = '+ request.data.get("maximum") +' ) \n Thanks & Regards OpenSCADA Support',"language":"english","route":"p","numbers":numbers}
            # result=requests.request("GET", url, headers=headers, params=querystring) 
            # print(result.text)            
            return HttpResponseRedirect('/alerts/')
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ALertConfigViewSet(viewsets.ModelViewSet):
    queryset = Alert.objects.all().order_by('-id')
    serializer_class = AlertSerializer 
