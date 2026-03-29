from django import forms
from configuration.models import ProjectName, FacilityName, EquipmentList

class TagForm(forms.Form):
    server = forms.CharField()
    group =  forms.CharField()
    tags =  forms.CharField()


class ProjectNameForm(forms.Form):
    project_name = forms.CharField()
    tm_no  = forms.CharField()


class FacilityNameForm(forms.Form):
    projects_name = forms.ModelChoiceField(queryset=ProjectName.objects.all().order_by('project_name'))
    facility_name = forms.CharField()
    ip_address = forms.CharField()
    remote_network = forms.BooleanField()

class EquipmentListForm(forms.Form):
    equip_id = forms.CharField()
    equip_name = forms.CharField()  
    slug = forms.SlugField()
    facility = forms.ModelChoiceField(queryset=FacilityName.objects.all().order_by('facility_name'))
    zone_of_facility = forms.CharField()
    equip_type = forms.CharField()
    active = forms.BooleanField()  
    qr_image = forms.ImageField()
    qr_image_cdn = forms.URLField()
    image = forms.ImageField()
    image_cdn = forms.URLField()
    des = forms.CharField()
    spec = forms.CharField()
    acc = forms.CharField()
    model = forms.CharField()
    manf = forms.CharField()
    agent = forms.CharField( )
    made_in = forms.CharField()
    width = forms.DecimalField( )
    height = forms.DecimalField()
    length = forms.DecimalField()
    volume = forms.DecimalField()
    created = forms.DateTimeField()

class EquipTagListForm(forms.Form):
    tag_address = forms.CharField()
    tag_description = forms.CharField()
    data_type = forms.CharField()
    equip_id = forms.ModelChoiceField(queryset=EquipmentList.objects.all().order_by('equip_name'))
    facility_name =  forms.ModelChoiceField(queryset=EquipmentList.objects.all().order_by('equip_name'))

class AlarmListForm(forms.Form):
    alarm_type = forms.CharField()
    facility_name =  forms.ModelChoiceField(queryset=EquipmentList.objects.all().order_by('equip_name'))
    equip_id = forms.ModelChoiceField(queryset=EquipmentList.objects.all().order_by('equip_name'))
    tag_address = forms.CharField()
    alarm_text = forms.CharField()
    priority = forms.CharField()
