from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import APIView
from rest_framework.response import Response
from robots.models import *
from robots.serializers import RobotsCCVSerializer
from django.http import JsonResponse
from django.db.models import Q
import datetime

import requests, json



class Robot_Data(APIView):
    

    def get_object(self, id):
        try:
            return RobotsCCV.objects.get(id=id)
        except RobotsCCV.DoesNotExist:
            raise Http404

    def get(self, request, id, format=None):
        robot_ccv_detail = self.get_object(id)
        serializer = RobotsCCVSerializer(robot_ccv_detail)
        return Response(serializer.data)        


    def put(self, request, id, format=None):
        device = self.get_object(id)
        print(request.data)
        device.color = request.data.get('color')
        device.save() 
        # serializer = RobotsCCVSerializer(device, data=request.data)
        # if serializer.is_valid():
        #     serializer.save()
        #     return Response(serializer.data)
        return Response("color Inserted.. ")

    def delete(self, request, id, format=None):
        snippet = self.get_object(id)
        
        snippet.delete()
        return Response("Deleted")    

    def post(self, request, id, format=None):
        slug = self.get_object(id)
        x=slug.id
        # print(slug.name,"aaaaaaaaaaaaaa")
        # x = s[len(s)-1]
        robot_ccv = RobotsCCV.objects.get(id=slug.id)
        # print(length)
        
        if (x+1)%2 == 0:
                RobotsCCV.objects.create(name= "CCV" + str(x+1),  robot_id=1, x_cord = robot_ccv.x_cord, y_cord = robot_ccv.y_cord - 868.2287997, color = robot_ccv.color, color_hex = "#fff", active = True)
        else:
                RobotsCCV.objects.create(name= "CCV" + str(x+1), robot_id=1, x_cord = robot_ccv.x_cord + 52.9166693, y_cord = robot_ccv.y_cord + 868.2287997, color = robot_ccv.color, color_hex = "#fff", active = True)    
        
        return Response("CREATED")




