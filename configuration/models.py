from django.db import models
# from PlantMimics.models import Plantfacility

from django.template.defaultfilters import slugify
# Create your models here.

class ProjectName(models.Model):
    project_name = models.CharField(max_length=50, blank=True, null=True)
    tm_no = models.CharField(max_length=10, blank=True, null=True)

    def __str__(self):
        return self.project_name

class FacilityName(models.Model):
    project_name = models.ForeignKey(ProjectName, on_delete=models.CASCADE, blank=True, null=True)
    facility_name = models.CharField(max_length=50, null=True, blank=True)
    ip_address = models.CharField(max_length=30, null=True, blank=True)
    remote_network = models.BooleanField(default=False)

    def __str__(self):
        return self.facility_name

    # def save(self, *args, **kwargs):
    #     if self.remote_network == True:
    #             self.ip_address = self.ip_address
    #     else:
    #         self.ip_address = "" 
    #     return super(FacilityName, self).save(*args, **kwargs)

class EquipmentList(models.Model):
    equip_id = models.CharField(max_length=15, blank=True, null=True)
    equip_name = models.CharField(max_length=100, blank=True, null=True)  
    slug = models.SlugField(max_length=60, null=True, blank=True, help_text="Will be auto-filled", db_index=True)
    facility = models.ForeignKey(FacilityName, on_delete=models.CASCADE, blank=True, null=True)
    zone_of_facility = models.CharField(max_length=60, null=True, blank=True)
    equip_type = models.CharField(max_length=100, null=True,blank=True)
    active = models.BooleanField(default=True,blank=True)  
    qr_image = models.ImageField(upload_to='plant/equip/qr',null=True, blank=True)
    qr_image_cdn = models.URLField(null=True, blank=True)
    image = models.ImageField(upload_to='plant/equip/image',null=True, blank=True)
    image_cdn = models.URLField(null=True, blank=True)
    des = models.CharField(max_length=2000, help_text="Equipment Description", default='', null=True, blank=True)
    spec = models.CharField(max_length=2000,help_text="Specifications of the equipment", default='', null=True, blank=True)
    acc = models.CharField(max_length=2000, help_text="Accesories of the equipment", default='', null=True, blank=True)
    model = models.CharField(max_length=50, help_text="Model Number", default='', null=True, blank=True)
    manf = models.CharField(max_length=100, help_text="Equipment Manufactured by", default='', null=True, blank=True)
    agent = models.CharField(max_length=200, help_text="Supplier of equipment", default='', null=True, blank=True)
    made_in = models.CharField(max_length=25, help_text="Manufacturer country name fill <strong> Local / Imported </strong>", default='', null=True, blank=True)
    width = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    height = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    length = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    volume = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    manual = models.CharField(default='', max_length=100, null=True, blank=True)
    contact = models.CharField(default='', max_length=100, null=True, blank=True)
    contact_maker = models.CharField(default='', max_length=30, null=True, blank=True)
    contact_address = models.CharField(default='', max_length=100, null=True, blank=True)
    contact_person = models.CharField(default='', max_length=30, null=True, blank=True)
    contact_number = models.CharField(default='', max_length=20, null=True, blank=True)
    mail_at = models.EmailField(default='', max_length=25, blank=True, null=True)
    upload_file = models.ImageField(upload_to='plant/equip/file',null=True, blank=True)
    analysis = models.CharField(max_length=10, blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.equip_id)
        return super(EquipmentList, self).save(*args, **kwargs)

    def __str__(self):
        return self.equip_id

class EquipTagsList(models.Model):
    tag_address = models.CharField(max_length=30, blank=True, null=True)
    tag_description = models.CharField(max_length=150, blank=True, null=True)
    tag_slug = models.SlugField(max_length=60, null=True, blank=True, help_text="Will be auto-filled", db_index=True)
    data_type = models.CharField(max_length=10, blank=True, null=True)
    status_type = models.CharField(max_length=10, blank=True, null=True)
    equip_id = models.ForeignKey(EquipmentList, related_name='tag_equip_id', on_delete=models.CASCADE, blank=True, null=True)
    facility_name =  models.ForeignKey(FacilityName, related_name='tag_facility_name', on_delete=models.CASCADE, blank=True, null=True)
    project_name = models.ForeignKey(ProjectName, related_name="tag_project_name", on_delete=models.CASCADE, blank=True, null=True)
    status=models.CharField(max_length=200, null=True, blank=True)
    start_stop = models.CharField(max_length=10, blank=True, null=True)
    control_type=models.CharField(max_length=200, null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.tag_slug:
            tag_add = self.tag_address.split("_")
            tag_add = tag_add[0]+"_"+tag_add[1]+"_"+tag_add[2]+"_"+tag_add[3]+"_"+"2"
            self.tag_slug = slugify(tag_add) 
            # print(self.tag_slug)
        return super(EquipTagsList, self).save(*args, **kwargs)  



    def __str__(self):
        return self.tag_address


# class AndonTagsList(models.Model):
#     tag_address = models.CharField(max_length=30, blank=True, null=True)
#     tag_description = models.CharField(max_length=150, blank=True, null=True)
#     tag_slug = models.SlugField(max_length=60, null=True, blank=True, help_text="Will be auto-filled", db_index=True)
#     data_type = models.CharField(max_length=10, blank=True, null=True)
#     status_type = models.CharField(max_length=10, blank=True, null=True)
#     equip_id = models.ForeignKey(EquipmentList, related_name='tag_equip_id', on_delete=models.CASCADE, blank=True, null=True)
#     facility_name =  models.ForeignKey(FacilityName, related_name='tag_facility_name', on_delete=models.CASCADE, blank=True, null=True)
#     project_name = models.ForeignKey(ProjectName, related_name="tag_project_name", on_delete=models.CASCADE, blank=True, null=True)
#     status=models.CharField(max_length=200, null=True, blank=True)
#     start_stop = models.CharField(max_length=10, blank=True, null=True)
#     control_type=models.CharField(max_length=200, null=True, blank=True)

#     def save(self, *args, **kwargs):
#         if not self.tag_slug:
#             tag_add = self.tag_address.split("_")
#             tag_add = tag_add[0]+"_"+tag_add[1]+"_"+tag_add[2]+"_"+tag_add[3]+"_"+"2"
#             self.tag_slug = slugify(tag_add) 
#             # print(self.tag_slug)
#         return super(AndonTagsList, self).save(*args, **kwargs)  



#     def __str__(self):
#         return self.tag_address        

  
class AlarmList(models.Model):
    alarm_type = models.CharField(max_length=200, blank=True, null=True)
    facility_name =  models.ForeignKey(FacilityName, related_name='alarm_facility_name', on_delete=models.CASCADE, blank=True, null=True)
    equip_id = models.ForeignKey(EquipmentList, related_name='alarm_equip_id', on_delete=models.CASCADE, blank=True, null=True)
    tag_address = models.CharField(max_length=20, blank=True, null=True)
    alarm_text = models.CharField(max_length=250, blank=True, null=True)
    priority = models.CharField(max_length=5, blank=True, null=True)
    project_name = models.ForeignKey(ProjectName, related_name="alarm_list_project", on_delete=models.CASCADE, blank=True, null=True)
    def __str__(self):
        return self.alarm_text    

class ItipsModules(models.Model):
    modules = models.CharField(max_length=1000, null= True, blank=True)
    license_key = models.CharField(max_length=1000, default="")
    requested_by = models.CharField(max_length=1000, default="")
    status = models.CharField(max_length=50, default="")
    requested_on = models.DateTimeField(auto_now_add=True)


    def save(self, *args, **kwargs):
        if not self.id:
            self.license_key = slugify(self.equip_name)
        return super(ItipsModules, self).save(*args, **kwargs)

    def __str__(self):
        return self.modules



# class Tag(models.Model):
#     server = models.CharField(max_length=50, help_text="Ip address of the server", blank=True , null=True )
#     equip_id = models.CharField(max_length=150 , blank=True , null=True )
#     # created = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.equip_id


# class PlantAlertConfiguration(models.Model):
#     name = models.CharField(max_length=50, blank=True , null=True)
#     zone_of_facility = models.ForeignKey(Plantfacility, on_delete=models.CASCADE, null=True)
#     minimum = models.CharField(max_length=50, blank=True, null=True)
#     maximum = models.CharField(max_length=50, blank=True, null=True)
#     notification = models.CharField(max_length=50, blank=True, null=True)
#     fac_io = models.OneToOneField(Trends, on_delete=models.CASCADE, null=True)

#     # created = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.name
class EquipTagSP (models.Model):
    tag_description = models.ForeignKey(EquipTagsList,related_name='tag_desc', on_delete=models.CASCADE, blank=True, null=True)
    value=models.FloatField(max_length=20, blank=True, null=True)


class KepwareModel (models.Model):
    iot_license = models.CharField(max_length=50, blank=True , null=True) 
    mitsubishi_license = models.CharField(max_length=50, blank=True , null=True)
    ip_address = models.CharField(max_length=100 ,null=True, blank=True)