# from pretreatment_data.models import pus_111
from django.contrib.auth.models import User
import django_filters
from django import forms
import rest_framework
from alarm.models import alarmlist



class DateInput(forms.DateInput):
    input_type = 'date'


# class Pus111Filter(django_filters.rest_framework.FilterSet):
#     date = django_filters.DateFilter( lookup_expr="icontains",
#         widget=DateInput(
#             attrs={'id': 'datetimepicker',
#                    'class':'input-group date'}))
#     class Meta:
#         model = pus_111
#         fields = ['equip_id', 'temperature', 'frequency', 'vibration', 'current', 'date','date']

class AlarmListFilter(django_filters.FilterSet):
    class Meta:
        model = alarmlist
        fields = ['type', 'zone', 'i_o', 'name', 'priority',]
