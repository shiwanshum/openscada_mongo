from rest_framework import serializers
from Trends.models import *
from django.contrib.auth.models import User
from django.conf import settings
# import request


class TrendsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trends
        fields = (
            'fac_name','fac_tag_name','fac_tag_add', 'created',
            )

class TrendsDataSerializer(serializers.ModelSerializer):
    facility = TrendsSerializer(many=False, read_only=True)
    class Meta:
        model = TrendsData
        fields = (
            'facility','tag_name', 'data', 'created',
            )

class TrendsOnlyDataSerializer(serializers.ModelSerializer):
    created = serializers.DateTimeField(format='%d-%m-%Y  %H:%M:%S')
    data = serializers.FloatField()
    class Meta:
        model = TrendsData
        fields = (
            'data', 'created',
            )
