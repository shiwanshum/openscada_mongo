from rest_framework import serializers
# from Configuration.models import PlantAlertConfiguration
from django.contrib.auth.models import User
from django.conf import settings
from accounts.models import UserProfile
from rest_framework.decorators import api_view, permission_classes

# import request

# @permission_classes((IsAuthenticated, ))
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('username','first_name', 'last_name')


# @permission_classes((IsAuthenticated, ))
class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = UserProfile
        fields = (
           'id', 'user', 'email', 'phone', 'level','profile_photo',
            )

