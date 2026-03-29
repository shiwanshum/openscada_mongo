from rest_framework.views import APIView
from rest_framework.response import Response
import requests, json
from quality.models import bodydata
from quality.serializers import BodyDataSerializer

class BodyDataAPI(APIView):
    
    
   def post(self, request, format=None): 
        print(request.data)
        vinno = request.POST.get('vin_no')
        data = bodydata.objects.get(vinno=request.data.get('vin_no'))
        serializer =  BodyDataSerializer(data)
        print("API", serializer.data)
        return Response(serializer.data)