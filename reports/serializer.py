from rest_framework import serializers
from data_logs.models import  EquipmentDataLog
from django.contrib.auth.models import User
from django.conf import settings
from django.core.exceptions import ObjectDoesNotExist
from django.http import Http404
# import request



class EquipmentDataLogSerializer(serializers.ModelSerializer):
    tag_address = serializers.SerializerMethodField()
    facility =  serializers.SerializerMethodField()
    project_name = serializers.SerializerMethodField()
    tag_desc =serializers.SerializerMethodField()
    
    def get_tag_address(self, obj):
        return obj.tag_address.tag_address

    def get_tag_desc(self, obj):
        return obj.tag_address.tag_description   

    def get_facility(self, obj):
        return obj.facility.facility_name

    def get_project_name(self, obj):
        return obj.project_name.project_name    

    class Meta:
        model = EquipmentDataLog
        fields = (
            'id',  'tag_address', 'value', 'facility', 'project_name', 'equip_name', 'active', 'logged_at', 'tag_desc'

        )  


class TESTLogSerializer(serializers.ModelSerializer):
      class Meta:
        model = EquipmentDataLog
        fields = (
            'value', 'logged_at', 

        ) 