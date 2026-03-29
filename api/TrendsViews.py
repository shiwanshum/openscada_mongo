from django.shortcuts import render
from Trends.models import TrendsData
from rest_framework.views import APIView
from rest_framework.response import Response
from Trends.serializers import TrendsDataSerializer, TrendsOnlyDataSerializer
from django.db.models import Q
import datetime
from datetime import timedelta
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
import pprint


class TrendData(APIView):
    """
    Get Trends
    """
    

    def get(self, request, fac_name,format=None):
        trend = TrendsData.objects.filter(facility__fac_name=fac_name)
        serializer = TrendsDataSerializer(trend, many=True,)
        return Response(serializer.data)

    def post(self, request, fac_name,format=None):
        if request.POST.get('days') == '0' or 'days' not in request.POST:
            date = datetime.datetime.now() - datetime.timedelta(hours=1)
            # try:
            inside_tempr = TrendsData.objects.filter(tag_name=request.POST.get('inside_temp'), facility__fac_name=fac_name, created__gt=date )
            if inside_tempr.count() < 1 :
                inside_tempr = TrendsData.objects.filter(tag_name=request.POST.get('inside_temp'), facility__fac_name=fac_name)[:100]

            inside_temp_serializer = TrendsOnlyDataSerializer(inside_tempr, many=True)

            inside_humidity = TrendsData.objects.filter(tag_name=request.POST.get('inside_hum'), facility__fac_name=fac_name, created__gt=date)
            
            if inside_humidity.count() < 1:
                inside_humidity = TrendsData.objects.filter(tag_name=request.POST.get('inside_hum'), facility__fac_name=fac_name)[:100]
            
            inside_hum_serializer = TrendsOnlyDataSerializer(inside_humidity, many=True)


            ambient_tempr = TrendsData.objects.filter(tag_name=request.POST.get('ambient_temp'), facility__fac_name=fac_name, created__gt=date)
            if ambient_tempr.count() < 1:
                ambient_tempr = TrendsData.objects.filter(tag_name=request.POST.get('ambient_temp'), facility__fac_name=fac_name)[:100]
            ambient_tempr_serializer = TrendsOnlyDataSerializer(ambient_tempr, many=True)

            ambient_humidity = TrendsData.objects.filter(tag_name=request.POST.get('ambient_hum'), facility__fac_name=fac_name, created__gt=date)
            
            if ambient_humidity.count() < 1:
                ambient_humidity = TrendsData.objects.filter(tag_name=request.POST.get('ambient_hum'), facility__fac_name=fac_name)[:100]
                

            ambient_hum_serializer = TrendsOnlyDataSerializer(ambient_humidity, many=True)
            
            # except:
            #     pass
            return Response({
                    "inside_temp":inside_temp_serializer.data,
                    "inside_hum":inside_hum_serializer.data,
                    "ambient_temp":ambient_tempr_serializer.data,
                    "ambient_hum":ambient_hum_serializer.data
                    })
    
        else:
            timedelta = datetime.datetime.now() - datetime.timedelta(days=int(request.POST.get('days')))
            print(timedelta)
            date =   timedelta.date()
            try:
                inside_tempr = TrendsData.objects.filter(tag_name=request.POST.get('inside_temp'), facility__fac_name=fac_name, created__date=date )
                inside_temp_serializer = TrendsOnlyDataSerializer(inside_tempr, many=True)

                inside_humidity = TrendsData.objects.filter(tag_name=request.POST.get('inside_hum'), facility__fac_name=fac_name, created__date=date)
                inside_hum_serializer = TrendsOnlyDataSerializer(inside_humidity, many=True)

                ambient_tempr = TrendsData.objects.filter(tag_name=request.POST.get('ambient_temp'), facility__fac_name=fac_name, created__date=date)
                ambient_tempr_serializer = TrendsOnlyDataSerializer(ambient_tempr, many=True)

                ambient_humidity = TrendsData.objects.filter(tag_name=request.POST.get('ambient_hum'), facility__fac_name=fac_name, created__date=date)
                ambient_hum_serializer = TrendsOnlyDataSerializer(ambient_humidity, many=True)

            except:
                pass

            return Response({
                    "inside_temp":inside_temp_serializer.data,
                    "inside_hum":inside_hum_serializer.data,
                    "ambient_temp":ambient_tempr_serializer.data,
                    "ambient_hum":ambient_hum_serializer.data
                    })
