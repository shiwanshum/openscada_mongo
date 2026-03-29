from rest_framework import serializers
# from gen.models import Image, MediaImage
from alarm.models import alarmlist,UserAlarmLogs, RepairTime
from django.contrib.auth.models import User
from django.conf import settings
from data_logs.models import AlarmLog
# import request
import datetime


class UserAlarmLogSerializer(serializers.ModelSerializer):
    user__first_name = serializers.SerializerMethodField('get_user_full_name')
    # history = serializers.SerializerMethodField('get_i_o_history')
    def get_user_full_name(self, request):
        user = request.user
        name = user.first_name + " " + user.last_name
        return name

    # def get_i_o_history(self, request):
    #     print ("hello")
    #     historical_data = request.alarmlog.filter(i_o = self.alarmlog.i_o)[:5]
    #     print(historical_data)
    #     # name = user.first_name + " " + user.last_name
    #     return historical_data

    class Meta:
        model = UserAlarmLogs
        fields = (
            'user__first_name','action','created',
            )



class AlarmLogSerializer(serializers.ModelSerializer):
    # user = UserAlarmLogSerializer(source="get_ack_details")
    duration = serializers.SerializerMethodField('get_duration_time')
    # history = serializers.SerializerMethodField('get_i_o_history')

    # def get_i_o_history(self, obj):
    #     historical_data = UserAlarmLogs.objects.filter(alarmlog__i_o = obj.i_o).order_by('-created')[:5]
    #     serializer = UserAlarmLogSerializer(instance=historical_data, many=True)
    #     return serializer.data

    def get_duration_time(self, obj):
        if obj.endtime:
            lifetime =  obj.endtime - obj.starttime
            # print((datetime.datetime.min + lifetime).time())
            return (datetime.datetime.min + lifetime).time()
    # print (duration)
    class Meta:
        model = AlarmLog
        fields = (
            'id','type','zone','i_o','name', 'priority' , 'starttime', 'endtime', 'active' , 'acknowledged',  'duration', 
            )
