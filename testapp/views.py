from configuration.models import EquipmentList
from django.shortcuts import render
from django.http import HttpResponse, Http404
from rest_framework import viewsets
from configuration.serializers import  EquipmentListSerializer

def new(request):
    context = {}
    return render(request,"testapp/homes.html",context)


class EquipmentListViewSet(viewsets.ModelViewSet):
    queryset = EquipmentList.objects.all().order_by('-id')
    serializer_class = EquipmentListSerializer   

     







