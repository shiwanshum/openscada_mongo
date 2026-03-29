from rest_framework import serializers
# from gen.models import Image, MediaImage
from quality.models import model_parts, parts_reasons, bodydata, model_cat
from django.contrib.auth.models import User
from django.conf import settings


class ModelPartSerializer(serializers.ModelSerializer):
    class Meta:
        model = model_parts
        fields = ('id','parts_name', 'parts_photo','model',)


class ModelPartReasonSerializer(serializers.ModelSerializer):
    class Meta:
        model = parts_reasons
        fields = ('id','reason_name',)


class ModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = model_cat
        fields = ('id', 'model_name', 'model_photo')


class BodyDataSerializer(serializers.ModelSerializer):
    model =  serializers.SerializerMethodField()
    model_parts = serializers.SerializerMethodField()
    model_detail = serializers.SerializerMethodField()

    def get_model_detail(self, obj):
        mat = model_cat.objects.get(id=obj.model.id)
        serializer = ModelSerializer(mat) 
        return serializer.data
    
    def get_model_parts(self, obj):
        model_part = model_parts.objects.filter(model__id=obj.model.id)
        serializers = ModelPartSerializer(model_part, many=True)
        return serializers.data
    
    parts_reasons = serializers.SerializerMethodField()
    def get_parts_reasons(self, obj):
        model_part = parts_reasons.objects.filter(parts_name_fk__model__id=obj.model.id)
        serializers = ModelPartReasonSerializer(model_part, many=True)
        return serializers.data

    def get_model(self, obj):
        try:
            model_name = obj.model.model_name
            return model_name
        except:
            model_name= " "
            return  model_name  
    
    class Meta:
        model = bodydata
        fields = ('vinno','model_parts', 'model_detail', 'parts_reasons','model','color','ptzone1temp','ptzone2temp','ptzone3temp','ptzone4temp','ptzone5temp','dryofftempin','dryofftempout','paintboothtempin','paintboothtempout','paintboothhumidityin','paintboothhumidityout','preinspection','finalinspection')