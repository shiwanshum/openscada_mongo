from rest_framework import serializers
# from gen.models import Image, MediaImage
# from PlantMimics.models import PlantEquipmentData
from django.contrib.auth.models import User
from django.conf import settings


# class PlantEquipmentDataSerializer(serializers.ModelSerializer):
     # avgtemp = serializers.SerializerMethodField('get_average_temprature')
     # avgfreq = serializers.SerializerMethodField()
     # avgvib = serializers.SerializerMethodField()
     # avgcurr = serializers.SerializerMethodField()
     #
     #
     # def get_average_temprature(self, obj):
     #     historical_data = UserAlarmLogs.objects.filter(alarmlog__i_o = obj.i_o).order_by('-created')[:5]
     #     serializer = UserAlarmLogSerializer(instance=historical_data, many=True)
     #     return serializer.data

    # class Meta:
    #     model = PlantEquipmentData
    #     fields = ('equip_id', 'temperature','vibration','frequency','current', 'date', )
