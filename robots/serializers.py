from rest_framework import serializers
from robots.models import *
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User




class RobotsCCVSerializer(serializers.ModelSerializer):

    slug_name = serializers.SerializerMethodField()

    def get_slug_name(self, obj):
        return obj.robot.slug

        
        
   
    class Meta:
        model = RobotsCCV
        fields = (
            
             'id',
           'robot',
           'name',
           'x_cord',
           'y_cord',
           'color',
           'color_hex',
           'slug_name',
           )

