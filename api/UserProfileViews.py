from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.models import UserProfile
import requests, json
from accounts.serializers import UserProfileSerializer
from rest_framework import status
from django.shortcuts import render, HttpResponse, HttpResponseRedirect

class UserProfileLevelData(APIView):
    """Read OPeration On UserProfile Level Wise"""
    def get(self, request, level,  format=None):
       users = UserProfile.objects.filter(level=level)
       serializer = UserProfileSerializer(users, many=True)
       return Response(serializer.data)



class UserProfileCrud(APIView):
    """
    Retrieve, update or delete a UserProfile instance.
    """

    def get_object(self, pk):
        try:
            return UserProfile.objects.get(pk=pk)
        except UserProfile.DoesNotExist:
            raise Http404

    def get(self, request, pk, format=None):
        profile = self.get_object(pk)
        serializer = UserProfileSerializer(profile)
        return Response(serializer.data)

    def post(self, request, pk, format=None):
        try:
            profile = self.get_object(pk)
            if 'email' in request.POST:
                profile.email = request.POST.get('email')
            if 'phone' in request.POST:
                profile.phone = request.POST.get('phone')
            if 'level' in request.POST:
                profile.level = request.POST.get('level')
            profile.save()
            return HttpResponseRedirect('/userconfiguration/')
        except:
            return Response(status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk, format=None):
        profile = self.get_object(pk)
        profile.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)