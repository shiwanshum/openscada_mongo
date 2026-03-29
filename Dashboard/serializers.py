from rest_framework import serializers
from configuration.models import EquipmentList,EquipTagsList ,AlarmList, FacilityName
from configuration.serializers import ProjectNameSerializer,FacilityNameSerializer
import datetime
from Dashboard.models import *




class ProjectFacProcessFlowSerializer(serializers.ModelSerializer):
    project_name=ProjectNameSerializer(read_only=True)
    project_name_id = serializers.PrimaryKeyRelatedField(
        queryset=ProjectName.objects.all(), source='project_name', write_only=True)
    facility_name = FacilityNameSerializer(read_only=True)
    facility_name_id = serializers.PrimaryKeyRelatedField(
        queryset=FacilityName.objects.all(), source='facility_name', write_only=True)
   
    class Meta:
        model = ProjectFacProcessFlow
        fields = (
            'id','facility_name_id','project_name','project_name_id','facility_name', 'svg_html',
        ) 

















