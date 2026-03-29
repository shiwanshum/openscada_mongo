from rest_framework import serializers
from configuration.models import  ProjectName, FacilityName, EquipmentList, EquipTagsList, AlarmList, ItipsModules
from django.contrib.auth.models import User
from django.conf import settings
from django.core.exceptions import ObjectDoesNotExist
from django.http import Http404
# import request

class AlertConfigurationSerializer(serializers.ModelSerializer):
    class Meta:
        # model = PlantAlertConfiguration
        fields = (
           'id', 'name', 'zone_of_facility', 'minimum', 'maximum', 'notification'
            )

class FacilityNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = FacilityName
        fields = ('id', 'facility_name', 'ip_address', 'remote_network')


class ProjectNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectName
        fields = ('id', 'project_name','tm_no',)

class EquipmentListSerializer(serializers.ModelSerializer):
    facility_name = serializers.SerializerMethodField()

    def get_facility_name(self, obj):
        try:
            fac = FacilityName.objects.get(id=obj.facility.id)
            name = fac.facility_name
        except ObjectDoesNotExist:
            name = " "
            raise Http404

        return name

    class Meta:
        model = EquipmentList
        fields = (
            'equip_id', 'equip_name', 'slug', 'facility_name', 'zone_of_facility', 'equip_type', 'active', 'qr_image', 'qr_image_cdn', 'image', 'image_cdn', 'des', 'spec', 'acc', 'model', 'manf', 'agent', 'made_in', 'width', 'height', 'length', 'volume', 'created', 'manual', 'contact', 'contact_maker', 'contact_address', 'contact_person', 'contact_number', 'mail_at', 'id', 'analysis',
        )         

class EquipmentTagListSerializer(serializers.ModelSerializer):
    facility_name = serializers.SerializerMethodField()
    equip_name = serializers.SerializerMethodField()

    def get_facility_name(self, obj):
        if obj.facility_name:
            fac = FacilityName.objects.get(id=obj.facility_name.id)
            name = fac.facility_name
        else:
            name = " "
        return name
        

    def get_equip_name(self, obj):
        if obj.equip_id:
            equip = EquipmentList.objects.get(id=obj.equip_id.id)
            return equip.equip_name
        else:
            equip = " "

    class Meta:
        model = EquipTagsList
        fields = (
            'id','tag_address','tag_description','data_type','status_type','equip_name','facility_name', 'start_stop',
        ) 

class AlarmListSerializer(serializers.ModelSerializer):
    facility_name = serializers.SerializerMethodField()
    equip_name = serializers.SerializerMethodField()

    def get_facility_name(self, obj):
        if obj.facility_name:
            fac = FacilityName.objects.get(id=obj.facility_name.id)
            name = fac.facility_name
        else:
            name = " "
        return name
        

    def get_equip_name(self, obj):
        try:
            equip = EquipmentList.objects.get(id=obj.equip_id.id)
            return equip.equip_name
        except:
            pass
            
          

    class Meta:
        model  = AlarmList
        fields = (
           'id', 'alarm_type','facility_name','equip_name','tag_address','alarm_text','priority',
        )

class ItipsModulesSerializer(serializers.ModelSerializer):

    class Meta:
        model = ItipsModules
        fields = (
            'id', 'modules', 'license_key', 'requested_by', 'status', 'requested_on',

        )          