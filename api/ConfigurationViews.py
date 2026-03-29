from configuration.models import ProjectName, FacilityName, EquipmentList, AlarmList, EquipTagsList, ItipsModules,EquipTagSP, KepwareModel
from configuration.serializers import ProjectNameSerializer, FacilityNameSerializer, EquipmentListSerializer, EquipmentTagListSerializer, AlarmListSerializer, ItipsModulesSerializer
from django.core.exceptions import ObjectDoesNotExist
import datetime
import requests
from rest_framework import status
from rest_framework.response import Response
from django.http import Http404
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from datetime import timedelta
from django.utils.decorators import method_decorator
from django.views.generic import View
from rest_framework import viewsets
from rest_framework.decorators import action, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.views import APIView
from data_logs.userlog import LogActivity

class ProjectListViewSet(viewsets.ModelViewSet):
    queryset = ProjectName.objects.all().order_by('-id')
    serializer_class = ProjectNameSerializer

    @action(detail=True, methods=['get'])
    def get_facilities(self, request, pk):
        queryset = FacilityName.objects.filter(project_name=pk)
        queryset_Serializer = FacilityNameSerializer(queryset, many=True)
        queryset_a_Serializer = queryset_Serializer.data
        return Response(queryset_a_Serializer)

    @action(detail=True, methods=['delete'])
    def detele_project(self, request, pk):
        try:
            queryset = ProjectName.objects.get(id=pk)
            queryset.delete()
            return Response("Project Deleted Succesfully")
        except ObjectDoesNotExist:
            raise Http404

    @action(detail=True, methods=['put'])        
    def update_project(self,request,pk):
        try:
            queryset = ProjectName.objects.filter(id=pk).update(project_name=request.POST.get("project_name"), tm_no=request.POST.get("tm_no"))
            return Response(status=status.HTTP_200_OK)
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def create_project(self,request):
        try:
            queryset = ProjectName.objects.create(project_name=request.POST.get("project_name"), tm_no = request.POST.get("tm_no"))
            queryset.save()
            return Response(status=status.HTTP_200_OK)
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)


   
class FacilityListViewSet(viewsets.ModelViewSet):
    queryset = FacilityName.objects.all().order_by('-id')
    serializer_class = FacilityNameSerializer
    # permission_classes = [IsAccountAdminOrReadOnly]
    permission_classes = [AllowAny]

    @action(detail=True, methods=['get'])
    def get_facilities(self, request, pk):
        try:
            queryset = FacilityName.objects.filter(project_name__id=pk)
        except ObjectDoesNotExist:
            raise Http404
        try:
            serializer = self.serializer_class(queryset, many=True)
            return Response(serializer.data)
        except ObjectDoesNotExist:
            return Response(serializer.errors,
                            status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['delete'])
    def detele_facility(self, request, pk):
        try:
            queryset = FacilityName.objects.get(id=pk)
            queryset.delete()
            return Response("Facility Deleted Succesfully")
        except ObjectDoesNotExist:
            raise Http404

    @action(detail=True, methods=['put'])        
    def update_facility(self,request,pk):

        try:
            queryset = FacilityName.objects.filter(id=pk).update(facility_name=request.POST.get("facility_name"),ip_address=request.POST.get("ip_address"))
            return Response(status=status.HTTP_200_OK)
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)       
        
    @action(detail=True, methods=['post'])
    def create_facility(self,request):
        try:
            proj_name = ProjectName.objects.get(id=request.POST.get('project_name'))
            
            if request.POST.get('ip_address') != "":
                remote = True
            else:
                remote = False
            queryset = FacilityName.objects.create(project_name = proj_name,
                                        facility_name = request.POST.get("facility_name") or None,
                                        ip_address = request.POST.get("ip_address") or None,
                                        remote_network = remote
                                        )
            queryset.save()
            return Response(status=status.HTTP_200_OK)
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)
            

class EquipmentListViewSet(viewsets.ModelViewSet):
    queryset = EquipmentList.objects.all().order_by('-id')
    serializer_class = EquipmentListSerializer

    @action(detail=True, methods=['delete'])
    def detele_equipment(self, request, pk):
        try:
            queryset = EquipmentList.objects.get(id=pk)
            queryset.delete()
            return Response("Equipment Deleted Succesfully")
        except ObjectDoesNotExist:
            raise Http404
            
    @action(detail=True, methods=['put'])        
    def update_equip(self,request,pk):

        eq_facility = FacilityName.objects.get(facility_name=request.POST.get("facility"))

        try:
            queryset = EquipmentList.objects.filter(id=pk).update(equip_id=request.POST.get("equip_id"),equip_name=request.POST.get("equip_name"),zone_of_facility=request.POST.get("zone_of_facility"),
                    equip_type=request.POST.get("equip_type"),des=request.POST.get("des"),acc=request.POST.get("acc"),spec=request.POST.get("spec"),
                    model=request.POST.get("model"),made_in=request.POST.get("made_in"),manf=request.POST.get("manf"),agent=request.POST.get("agent"),
                    facility = eq_facility)
            return Response(status=status.HTTP_200_OK)
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def create_equipment(self,request):
        try:
            if 'qr_image' in request.POST:
                qr_image = request.POST.get('qr_image')
            else:
                qr_image = ''
            if 'qr_image_cdn' in request.POST:
                qr_image = request.POST.get('qr_image_cdn')
            else:
                qr_image_cdn = ''
            if 'image' in request.POST:
                image = request.POST.get('image')
            else:
                image = ''
            if 'image_cdn' in request.POST:
                image_cdn = request.POST.get('image_cdn')
            else:
                image_cdn = ''                 
            queryset = EquipmentList.objects.create(equip_id=request.POST.get('equip_id') or None, 
                                            equip_name=request.POST.get('equip_name') or None,  
                                            facility=FacilityName.objects.get(id=request.POST.get('facility_name')),
                                            zone_of_facility=request.POST.get('zone_of_f)acility') or None, 
                                            equip_type=request.POST.get('equip_type') or None, 
                                            active=request.POST.get('active') or None, 
                                            qr_image=qr_image, 
                                            qr_image_cdn=qr_image_cdn, 
                                            image=image, 
                                            image_cdn=image_cdn, 
                                            des=request.POST.get('des') or None, 
                                            spec=request.POST.get('spec') or None, 
                                        acc=request.POST.get('acc') or None, 
                                        model=request.POST.get('model') or None, 
                                        manf=request.POST.get('manf') or None, 
                                        agent=request.POST.get('agent') or None, 
                                        made_in=request.POST.get('made_in') or None,
                                        upload_file = request.POST.get('file') or None, 
                                        )
            queryset.save()
            return Response(status=status.HTTP_200_OK)
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)



class EquipmentTagListViewSet(viewsets.ModelViewSet):
    queryset = EquipTagsList.objects.all().order_by('-id')
    serializer_class = EquipmentTagListSerializer

    @action(detail=True, methods=['delete'])
    def detele_equiptag(self, request, pk):
        try:
            queryset = EquipTagsList.objects.get(id=pk)
            queryset.delete()
            return Response("EquipmentTag Deleted Succesfully")
        except ObjectDoesNotExist:
            raise Http404

    @action(detail=True, methods=['put'])        
    def update_equip_tag(self,request,pk):
        tag_equip_id = EquipmentList.objects.get(equip_id=request.POST.get("equip_id"))
        tag_facility_name = FacilityName.objects.get(facility_name=request.POST.get("facility_name"))

        try:
            queryset = EquipTagsList.objects.filter(id=pk).update(tag_address=request.POST.get("tag_address"), tag_description=request.POST.get("tag_description"),
                data_type=request.POST.get("data_type"), equip_id=tag_equip_id, facility_name=tag_facility_name)
            return Response(status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def create_equiptag(self,request):
        try:
            queryset = EquipTagsList.objects.create(tag_address=request.POST.get('tag_address'), tag_description=request.POST.get('tag_description'), data_type=request.POST.get('data_type'),
                                                equip_id=EquipmentList.objects.get(equip_id=request.POST.get('equip_id')), 
                                                facility_name=FacilityName.objects.get(facility_name=request.POST.get('facility_name')))
            queryset.save()
            return Response(status=status.HTTP_200_OK)
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class AlarmListViewSet(viewsets.ModelViewSet):
    queryset = AlarmList.objects.all().order_by("-id")
    serializer_class = AlarmListSerializer

    @action(detail=True, methods=['delete'])
    def detele_alarm(self, request, pk):
        try:
            queryset = AlarmList.objects.get(id=pk)
        except ObjectDoesNotExist:
            raise Http404
        queryset.delete()
        return Response("AlarmList Deleted Succesfully")

    @action(detail=True, methods=['put'])        
    def update_alarm(self,request,pk):
        alarm_equip_id = EquipmentList.objects.get(equip_id=request.POST.get("equip_id"))
        alarm_facility_name = FacilityName.objects.get(facility_name=request.POST.get("facility_name"))

        try:
            queryset = AlarmList.objects.filter(id=pk).update(alarm_type=request.POST.get("alarm_type"), tag_address=request.POST.get("tag_address"),
                    alarm_text=request.POST.get("alarm_text"),priority=request.POST.get("priority"), equip_id=alarm_equip_id,facility_name=alarm_facility_name)
            return Response(status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def create_alarm(self,request):
        try:
            queryset = AlarmList.objects.create(alarm_type=request.POST.get('alarm_type'), facility_name=FacilityName.objects.get(facility_name=request.POST.get('facility_name')),equip_id=EquipmentList.objects.get(equip_id=request.POST.get('equip_id')),tag_address=request.POST.get('tag_address'),alarm_text=request.POST.get('alarm_text'), priority=request.POST.get('priority'))
            queryset.save()
            return Response(status=status.HTTP_200_OK)
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)   


class ItipsModulesViewSet(viewsets.ModelViewSet):
    queryset = ItipsModules.objects.all().order_by("-id")
    serializer_class = ItipsModulesSerializer

    @action(detail=True, methods=['delete'])
    def detele_alarm(self, request, pk):
        try:
            queryset = ItipsModules.objects.get(id=pk)
            queryset.delete()
            return Response("AlarmList Deleted Succesfully")
        except ObjectDoesNotExist:
            raise Http404        


class UpdateSP(APIView):
    
    def post(self,request,format=None):
        print(request.POST)
        print(EquipTagsList.objects.filter(tag_description = request.data.get('des')))
        tag_data = EquipTagsList.objects.get(tag_description = request.data.get('des'))
        print(tag_data)
        user = request.data.get("user")
        cust_data= {
                    "id":"TIPS."+tag_data.facility_name.facility_name+".TAG_DATA."+tag_data.tag_address,
                    "v":float(request.POST.get('up_vale'))
                    }
        get_url = KepwareModel.objects.get(iot_license = 'IOT')
        print('https://'+get_url.ip_address+'/iotgateway/write/')            
        kepware = requests.post('https://'+get_url.ip_address+'/iotgateway/write/', data=cust_data, verify=False)
        print(kepware,"*************")
        if tag_data.data_type == "bool":
            activity = "The value of "+request.data.get('des')+ "is changed/updated to "+request.data.get('up_vale')
        else:
            activity = "The value of "+request.data.get('des')+ "is changed/updated to "+request.data.get('up_vale')     
        LogActivity(user, activity, tag_data.tag_address)
        
        
        return Response("Updated successfully")

