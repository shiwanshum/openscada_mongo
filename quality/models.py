from django.db import models

# Create your models here.





class model_cat(models.Model):
    model_name = models.CharField(max_length=30)
    model_photo = models.ImageField(upload_to='quality/model_imgs/', null=True, blank=True)
    def __str__(self):
        return self.model_name

class model_parts(models.Model):
    parts_name = models.CharField(max_length=100)
    parts_photo = models.ImageField(upload_to='quality/parts_imgs/', null=True, blank=True)
    model = models.ForeignKey(model_cat, on_delete=models.CASCADE)

    def __str__(self):
        return self.parts_name

class parts_reasons(models.Model):
    reason_name = models.CharField(max_length=100)
    parts_name_fk = models.ForeignKey(model_parts, on_delete=models.CASCADE)

    def __str__(self):
        return self.reason_name



class bodydata(models.Model):
    vinno = models.CharField(max_length=20)
    model = models.ForeignKey(model_cat, null=True, blank=True, on_delete=models.SET_NULL)
    color = models.CharField(max_length = 20)
    ptzone1temp = models.IntegerField(blank=True , null=True)
    ptzone2temp = models.IntegerField(blank=True, null=True)
    ptzone3temp = models.IntegerField(blank=True, null=True)
    ptzone4temp = models.IntegerField(blank=True, null=True)
    ptzone5temp = models.IntegerField(blank=True, null=True)
    dryofftempin = models.IntegerField(blank=True, null=True)
    dryofftempout = models.IntegerField(blank=True, null=True)
    paintboothtempin = models.IntegerField(blank=True, null=True)
    paintboothtempout = models.IntegerField(blank=True, null=True)
    paintboothhumidityin = models.IntegerField(blank=True, null=True)
    paintboothhumidityout = models.IntegerField(blank=True, null=True)
    preinspection = models.CharField(max_length = 50 , blank=True, null=True)
    finalinspection = models.CharField(max_length = 50 , blank=True, null=True)
    def __str__(self):
        return self.vinno
