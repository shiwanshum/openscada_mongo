from rest_framework import serializers
# from gen.models import Image, MediaImage
from PlantMimics.models import *
from django.contrib.auth.models import User
from django.conf import settings
# import request

class PlantEquipmentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlantEquipments
        fields = ('name', 'slug', 'facility', 'zone_of_facility', 'type',  'active',  'equip_name', 'qr_image',
                  'qr_image_cdn',  'image',   'image_cdn',  'des',  'spec','acc', 'model', 'manf','agent', 'made_in', 'width', 'height', 'length', 'volume',
                  'created',
                )



class PlantMimicsSerializer(serializers.ModelSerializer):
    assets = serializers.SerializerMethodField('get_plant_equipments')

    def get_plant_equipments(self, obj):
        historical_data = PlantEquipments.objects.filter(facility_id = obj.id)
        serializer = PlantEquipmentsSerializer(instance=historical_data, many=True)
        return serializer.data

    class Meta:
        model = Plantfacility
        fields = (
            'id','facility_name','client_name','assets',
            )
