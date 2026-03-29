from django import forms

types =  [
    ('FAULT', 'FAULT'),
    ('WARNING', 'WARNING'),
    ('INFO', 'INFO'),
    ]

priorities =  [
    ('P1', 'P1'),
    ('P2', 'P2'),
    ('P3', 'P3'),
    ('P4', 'P4'),
    ]

zones = [
    ('PRETREATMENT', 'PRETREATMENT'),
    ('DRY-OFF OVEN', 'DRY-OFF OVEN'),
    ('BOOTH', 'BOOTH'),
    ('ED-COAT', 'ED-COAT'),
    ('ED-OVEN', 'ED-OVEN'),
    ]

class AlarmInsert(forms.Form):
    TYPE = forms.CharField(widget=forms.Select(choices = types, attrs={"class": "form-control"}))
    ZONE = forms.CharField(widget=forms.Select(choices = zones,attrs={"class": "form-control"}))
    I_O_ADDRESS = forms.CharField(widget=forms.TextInput(attrs={"class": "form-control"}))
    NAME = forms.CharField(widget=forms.TextInput(attrs={"class": "form-control"}))
    PRIORITY = forms.CharField(widget=forms.Select(choices = priorities,attrs={"class": "form-control"}))
