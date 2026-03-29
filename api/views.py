from django.shortcuts import render
# from pretreatment_data.serializers import PlantEquipmentDataSerializer
from quality.serializers import ModelPartSerializer, ModelPartReasonSerializer
# from Trends.serializers import TrendsDataSerializer
# from PlantMimics.models import PlantEquipmentData
from quality.models import *
# from Trends.models import TrendsData
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Avg
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.http import HttpResponse, HttpResponseRedirect
from django.views.decorators.csrf import csrf_exempt
import random
from data_logs.serializers import ScriptLogSerializer
from data_logs.models import ScriptLog
# Create your views here.


class PlantEquipmentsHistory(APIView):
    """
    update a snippet instance.
    """
    def get(self, request, equip_slug, format=None):
        plantequip_data = PlantEquipmentData.objects.filter(equip_id__slug=equip_slug)
        averages =plantequip_data.aggregate(avg_temp = Avg('temperature'),avg_freq=Avg('frequency'),avg_vib =Avg('vibration'),avg_curr =Avg('current') )
        serializer = PlantEquipmentDataSerializer(plantequip_data, many=True,)
        return Response({"data":serializer.data, "avg_temprature":averages['avg_temp'], "avg_vibration":averages['avg_vib'], "avg_current":averages['avg_curr'], "avg_frequency":averages['avg_freq'],})

class ModelsAPi(APIView):
    """
    Get Model Parts
    """

    def post(self, request,  format=None):
        model = model_cat()
        model.model_name = request.POST.get('name')
        model.model_photo = request.FILES.get('file')
        model.save()
        return Response(status=status.HTTP_200_OK)

    def put(self, request, format=None):
        try:
            model_part = model_cat.objects.get(id=pk).update(model_name=request.POST.get('part_name'), model_photo=request.FILES.get('image'))
            return Response(status=status.HTTP_200_OK)
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)


@csrf_exempt
def post(self, request,  format=None):
    # try:
    if request.method == "POST":

        print(request.POST)
        print(request.POST.get('name'))
        # model = model_cat()
        # model.model_name = request.POST.get('name')
        # # model.model_photo = request.FILES.get('file')
        # model.save()
        return Response(status=status.HTTP_200_OK)


class ModelPart(APIView):
    """
    Get Model Parts
    """
    def get(self, request, pk, format=None):
        model_part = model_parts.objects.filter(model__id=pk)
        serializer = ModelPartSerializer(model_part, many=True,)
        return Response(serializer.data)

    def post(self, request, pk, format=None):
        try:
            model_cat = model_cat.objects.get(id=pk)
            model_part = model_parts()
            model_part.parts_name = request.POST.get('part_name')
            model_part.parts_photo = request.FILES.get('image')
            model_part.model = model_cat
            model_part.save()
            return Response(status=status.HTTP_200_OK)
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk, format=None):
        try:
            model_part = model_parts.objects.get(id=pk).update(parts_name=request.POST.get('part_name'), parts_photo=request.FILES.get('image'))
            return Response(status=status.HTTP_200_OK)
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class ModelPartReasonData(APIView):
    """
    Get Model Parts
    """
    def get(self, request, pk, format=None):
        model_part = parts_reasons.objects.filter(parts_name_fk__id=pk)
        serializer = ModelPartReasonSerializer(model_part, many=True,)
        return Response(serializer.data)

    # def post(self, request, pk, format=None):
    #     try:
    #         model_cat = model_cat.objects.get(id=pk)
    #         model_part = model_parts()
    #         model_part.parts_name = request.POST.get('part_name')
    #         model_part.parts_photo = request.FILES.get('image')
    #         model_part.model = model_cat
    #         model_part.save()
    #         return Response(status=status.HTTP_200_OK)
    #     except Exception as e:
    #         return Response(status=status.HTTP_400_BAD_REQUEST)
    #
    # def put(self, request, pk, format=None):
    #     try:
    #         model_part = model_parts.objects.get(id=pk).update(parts_name=request.POST.get('part_name'), parts_photo=request.FILES.get('image'))
    #         return Response(status=status.HTTP_200_OK)
    #     except Exception as e:
    #         return Response(status=status.HTTP_400_BAD_REQUEST)

class GenerateRandomData(APIView):
    """
    Get Model Parts
    """
    def get(self, request, format=None):
        averages ={}
        averages['avg_temp'] = random.randint(32, 80)
        averages['avg_vib'] = round(random.uniform(0.5, 2.0), 2)
        averages['avg_curr'] = random.randint(25, 40)
        averages['avg_freq'] = random.randint(25, 50)
        return Response({"avg_temprature":averages['avg_temp'], "avg_vibration":averages['avg_vib'], "avg_current":averages['avg_curr'], "avg_frequency":averages['avg_freq'],})


class ScriptData(APIView):

    def get(self,request, format=None):
        script_data = ScriptLog.objects.all()
        script_data_log=ScriptLogSerializer(script_data,many=True)
        script_get = script_data_log.data 

        return Response(script_get)