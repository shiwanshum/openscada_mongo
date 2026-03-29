from rest_framework import serializers
from configuration.models import EquipTagsList 
from scada.serializers import EquipTagsListSerializer
from alert.models import Alert
from accounts.models import UserLevel

class AlertSerializer(serializers.ModelSerializer):
    tag_address = serializers.SerializerMethodField()
    class Meta:
        model = Alert
        fields =['tag_address',
                 'tag_description',
                 'min_value',
                 'max_value',
                 'sms',
                 'sms_level',
                 'email',
                 'email_level',
                 'push']

    def get_tag_address(self, object):
        tag=EquipTagsList.objects.get(id=object.tag_address.id)  
        return tag.tag_address  

class UserLevelSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserLevel
        fields =['user_level']