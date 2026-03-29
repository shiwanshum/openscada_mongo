from rest_framework import serializers
from data_logs.models import *
from django.contrib.auth.models import User
from django.conf import settings
from django.core.exceptions import ObjectDoesNotExist
from django.http import Http404
import datetime
# import request



class EquipmentDataLogSerializer(serializers.ModelSerializer):
    tag_address = serializers.SerializerMethodField()
    facility =  serializers.SerializerMethodField()
    project_name = serializers.SerializerMethodField()
    tag_name  =      serializers.SerializerMethodField()

    def get_tag_name(self,obj):
        return obj.tag_address.tag_description

    def get_tag_address(self, obj):
        return obj.tag_address.tag_address

    def get_facility(self, obj):
        return obj.facility.facility_name

    def get_project_name(self, obj):
        return obj.project_name.project_name    

    class Meta:
        model = EquipmentDataLog
        fields = (
            'id',  'tag_address','tag_name' ,'value', 'facility', 'project_name', 'equip_name', 'active', 'logged_at_date',

        )          


class ScriptLogSerializer(serializers.ModelSerializer):

    class Meta:
        model = ScriptLog
        fields = (
            'id','script_name','status','created_on','last_logged_at', 
            )

            

class UsersAlarmLogSerializer(serializers.ModelSerializer):

    alarmlog = serializers.SerializerMethodField()
    user =  serializers.SerializerMethodField()

    def get_alarmlog(self, obj):
        return obj.alarmlog.name

    def get_user(self, obj):
        return obj.user.username

   

    class Meta:
        model = UserAlarmLog
        fields = ('alarmlog','user','action','changed_zone','changed_priority','created',
            )


class AlarmsLogSerializer(serializers.ModelSerializer):
    history = serializers.SerializerMethodField('get_i_o_history')
    duration = serializers.SerializerMethodField('get_duration_time')
    starttime = serializers.SerializerMethodField('get_start_time')
    endtime = serializers.SerializerMethodField('get_end_time')
    facility = serializers.SerializerMethodField()

    def get_facility(self, obj):
        if obj.facility:
            return obj.facility.facility_name
        else:
            return 'No Fac'

    def get_i_o_history(self, obj):
        historical_data = UserAlarmLog.objects.filter(alarmlog__i_o = obj.i_o).order_by('-created')[:5]
        serializer = UsersAlarmLogSerializer(instance=historical_data, many=True)
        return serializer.data

    def get_duration_time(self, obj):
        if obj.endtime:
            lifetime =  obj.endtime - obj.starttime
            # print((datetime.datetime.min + lifetime).time())
            return (datetime.datetime.min + lifetime).time()
    def get_start_time(self, obj):
            
            return (obj.starttime.strftime("%Y-%m-%d %H:%M:%S"))
    def get_end_time(self, obj):
        if obj.endtime:
            
            return (obj.endtime.strftime("%Y-%m-%d %H:%M:%S"))              

    # print (duration)
    class Meta:
        model = AlarmLog
        fields = (
            'id','type','facility','i_o','name', 'priority' , 'starttime', 'endtime', 'active' , 'acknowledged',  'duration', 'history',
            )

class ExportReportLogsSerializer(serializers.ModelSerializer):

    generated_reports=serializers.SerializerMethodField('get_generated_report')

    class Meta:
        model = ExportReportLogs
        fields = (
            'id',
            'generated_for',
            'generated_by',
            'generated_on',
            'generated_reports',
            )
   
    def get_generated_report(self,obj):
        try:

        
            return obj.generated_report.url 
        except:
            return None

