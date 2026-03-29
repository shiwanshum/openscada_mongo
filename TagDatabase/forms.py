from django import forms


class TagInsert(forms.Form):
    Server = forms.CharField(widget=forms.TextInput(attrs={"id": "form-control"}))
    Group = forms.CharField(widget=forms.TextInput(attrs={"id": "form-control"}))
    Tag = forms.CharField(widget=forms.TextInput(attrs={"id": "form-control"}))
