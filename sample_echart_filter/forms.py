from django import forms


class Filter(forms.Form):
    FromDate = forms.CharField(widget=forms.TextInput(attrs={"class": "form-control"}))
    ToDate =  forms.CharField(widget=forms.TextInput(attrs={"class": "form-control"}))
    Parameter = forms.CharField(widget=forms.TextInput(attrs={"class": "form-control"}))
