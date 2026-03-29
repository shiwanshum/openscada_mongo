from rest_framework.views import APIView
from rest_framework.response import Response
from alert.models import Alert
from alert.serializers import AlertSerializer
from configuration.models import EquipmentList,EquipTagsList
from scada.serializers import EquipTagsListSerializer,EquipmentListSerializer

class AlertData(APIView):
    def get(self,request,tag_slug, format=None):
         alert_data_A = Alert.objects.filter(tag_address__tag_slug=tag_slug)
         alert_S=AlertSerializer(alert_data_A,many=True)
         alert_get = alert_S.data 

         return Response(alert_get)