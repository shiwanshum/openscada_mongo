from django.shortcuts import render
# from Configuration.models import PlantAlertConfiguration
from rest_framework.views import APIView
from rest_framework.response import Response
from configuration.serializers import AlertConfigurationSerializer
from django.db.models import Q
import datetime
from django.http import HttpResponse, HttpResponseRedirect
from django.core.mail import EmailMessage
from django.contrib.auth.models import User
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from accounts.models import Thread

import requests

class ChatFilter(APIView):
    """
    Get filtered Chat messages by days
    """
    def post(self, request, format=None):
        messages = []
        print(request.POST.get('days'))
        days = datetime.datetime.now()- datetime.timedelta(days=int(request.POST.get('days')))
        print("******************", days)
        thread_old= Thread.objects.get(id = request.POST.get('id'))
        print("*****************************", thread_old.chatmessage_set.filter(timestamp__year__gte=days.year,timestamp__month__gte=days.month,timestamp__day__gte=days.day).count())
        for data in thread_old.chatmessage_set.filter(timestamp__year__gte=days.year,timestamp__month__gte=days.month,timestamp__day__gte=days.day):
            # print(data.user)
            # print(data.thread.first)
            # print(data.thread.second)
            # print("********************************************************************")
            messages.append({
            "message":data.message,
            "user_full_name": data.user.first_name + ' ' + data.user.last_name,
            "user":data.user.id,
            "thread_id": data.thread.id,
            "time": data.timestamp.strftime('%H:%M')
            },)
        return Response(messages)
