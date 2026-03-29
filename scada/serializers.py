from rest_framework import serializers
from configuration.models import EquipmentList,EquipTagsList ,AlarmList, FacilityName
# from scada.models import alarmlog, UserAlarmLogs
import datetime
from data_logs.models import AlarmLog, EquipmentDataLog

# global summ 
# summ = 0
# def calculate_hours(start_time, end_time):
#     global summ 
#     diff = start_time - end_time
#     days, seconds = diff.days, diff.seconds
#     summ = summ + (seconds)
#     return summ
    


class EquipmentListSerializer(serializers.ModelSerializer):
    total_breakdown_hours = serializers.SerializerMethodField()
    total_healthy_hours = serializers.SerializerMethodField()
    facility = serializers.SerializerMethodField()

    def get_facility(self, obj):
    # fac=FacilityName.objects.get(id=object.facility_name)  
        return obj.facility.facility_name


    def get_total_breakdown_hours(self, object):
        summ = 0
        total_hours =0
        equip_total_healthy_hrs = EquipmentDataLog.objects.filter(equip_id=object.id, value=False).order_by("-id")
        for i, c in enumerate(equip_total_healthy_hrs):
            if i < len(equip_total_healthy_hrs)-1:
                diff = equip_total_healthy_hrs[i].logged_at_date - equip_total_healthy_hrs[i+1].logged_at_date
                # days, seconds = diff.days, diff.seconds
                summ = summ + (diff.seconds)
                total_hours = str(datetime.timedelta(seconds=summ))
        return total_hours

    def get_total_healthy_hours(self, object):
        summ = 0
        total__healthy_hours = 0
        equip_total_healthy_hrs = EquipmentDataLog.objects.filter(equip_id=object.id, value=True).order_by("-id")
        for i, c in enumerate(equip_total_healthy_hrs):
            if i < len(equip_total_healthy_hrs)-1:
                diff = equip_total_healthy_hrs[i].logged_at_date - equip_total_healthy_hrs[i+1].logged_at_date
                # days, seconds = diff.days, diff.seconds
                summ = summ + (diff.seconds)
                total__healthy_hours = str(datetime.timedelta(seconds=summ))
        return total__healthy_hours

    class Meta:
        model = EquipmentList
        fields = ['equip_id',
                    'equip_name',
                    'slug',
                    'facility',
                    'zone_of_facility',
                    'equip_type',
                    # 'active',
                    'qr_image',
                    'qr_image_cdn',
                    'image',
                    'image_cdn',
                    'des',
                    'spec',
                    'acc',
                    'model',
                    'manf',
                    'agent',
                    'made_in',
                    'width',
                    'height',
                    'length',
                    'volume',
                    'created',
                    'analysis',
                    'total_breakdown_hours',
                    'total_healthy_hours',
                    ]

class EquipTagsListSerializer(serializers.ModelSerializer):
    equip_id = serializers.SerializerMethodField()
    equip_name = serializers.SerializerMethodField()
    facility_name = serializers.SerializerMethodField()
    def get_facility_name(self, obj):
        # fac=FacilityName.objects.get(id=object.facility_name)  
        return obj.facility_name.facility_name
    
    class Meta:
        model = EquipTagsList
        fields =['tag_address',
                 'tag_description',
                 'tag_slug',
                 'data_type',
                 'equip_id',
                 'facility_name',
                 'start_stop',
                 'control_type',
                 'equip_name',
                 ]   

    def get_equip_id(self, object):
        equip=EquipmentList.objects.get(id=object.equip_id.id)  
        return equip.equip_name

    def get_equip_name(self, object):
        equip=EquipmentList.objects.get(id=object.equip_id.id)  
        return equip.equip_id


    
      
class  AlarmListSerializer(serializers.ModelSerializer):
    class Meta:
        model= AlarmList
        fields=['alarm_type',
                'facility_name',
                'equip_id',
                'tag_address',
                'alarm_text',
                'priority']

# class UserAlarmLogSerializer(serializers.ModelSerializer):
#     user__first_name = serializers.SerializerMethodField('get_user_full_name')
    # history = serializers.SerializerMethodField('get_i_o_history')
    # def get_user_full_name(self, request):
    #     user = request.user
    #     name = user.first_name + " " + user.last_name
    #     return name

    # def get_i_o_history(self, request):
    #     print ("hello")
    #     historical_data = request.alarmlog.filter(i_o = self.alarmlog.i_o)[:5]
    #     print(historical_data)
    #     # name = user.first_name + " " + user.last_name
    #     return historical_data

    # class Meta:
    #     model = UserAlarmLogs
    #     fields = (
    #         'user__first_name','action','created',
    #         )



class AlarmLogSerializer(serializers.ModelSerializer):
    # duration = serializers.SerializerMethodField('get_duration_time')
    # history = serializers.SerializerMethodField('get_i_o_history')
    facility =  serializers.SerializerMethodField()

    # def get_i_o_history(self, obj):
    #     historical_data = UserAlarmLogs.objects.filter(alarmlog__i_o = obj.i_o).order_by('-created')[:5]
    #     serializer = UserAlarmLogSerializer(instance=historical_data, many=True)
    #     return serializer.data

    def get_facility(self, obj):
        if obj.facility:
            return obj.facility.facility_name
        else:
            return 'No Fac'    
   
    class Meta:
        model = AlarmLog
        fields = (
            'id','type','facility','i_o','name', 'priority' , 'starttime', 'endtime', 'active' , 'acknowledged',  
            # 'history'
            )
