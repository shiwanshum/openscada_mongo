from configuration.models import EquipmentList,EquipTagsList,AlarmList,EquipTagSP,ProjectName
from rest_framework import serializers
from scada.serializers import EquipmentListSerializer,EquipTagsListSerializer, AlarmListSerializer
from accounts.serializers import UserProfileSerializer
from accounts.models import UserProfile , UserLevel
from data_logs.models import EquipmentDataLog
from alert.models import Alert
from alert.serializers import AlertSerializer ,UserLevelSerializer
import datetime
from scada.views import get_plc_data_kep

def RightSidePanelData(slug):
    # print("hello")
    equip_get= EquipmentList.objects.get(slug =slug)
    equip_list_Serializer= EquipmentListSerializer(equip_get)
    equip_L_Serializer=equip_list_Serializer.data
    

    tag_get=EquipTagsList.objects.filter(equip_id__slug=slug,data_type="float")
    # print(tag_get.project_name,"*******")
    equip_tag_Serializer = EquipTagsListSerializer(tag_get,many=True)
    equip_T_Serializer=equip_tag_Serializer.data
    
    tag_get_C=EquipTagsList.objects.filter(equip_id__slug=slug,data_type="bool")
    equip_tag_Serializer_C = EquipTagsListSerializer(tag_get_C,many=True)
    equip_C_Serializer=equip_tag_Serializer_C.data
    
    
    user_get_U =UserLevel.objects.all()
    user_get_S=UserLevelSerializer(user_get_U,many=True)
    user_get=user_get_S.data

    alert_get_A = Alert.objects.filter(tag_address__equip_id__slug=slug)
    alert_get_S=AlertSerializer(alert_get_A,many=True)
    alert_get = alert_get_S.data

    project = equip_get.facility.project_name
    facility = equip_get.facility

    if str(facility) == 'CL_AIR_SUPPLY_UNIT':
            try:
                print("hello")
                tag_data = get_plc_data_kep('CL_BOOTH',project,"float", facility)
                bool_data = get_plc_data_kep('CL_BOOTH',project,"bool", facility) 
            except:
                tag_data  = {'CL':"no_data"}
                bool_data = {'CL':"no_data"}      

    elif str(facility) == 'CL_SLUDGER' :
            try:
                tag_data = get_plc_data_kep('CL_BOOTH',project,"float", facility)
                bool_data = get_plc_data_kep('CL_BOOTH',project,"bool", facility)
            except:
                tag_data  = {'CL':"no_data"}
                bool_data = {'CL':"no_data"}    

    elif str(facility) == 'TCL_AIR_SUPPLY_UNIT' :
            try:
                tag_data = get_plc_data_kep('TCL_BOOTH',project,"float", facility)
                bool_data = get_plc_data_kep('TCL_BOOTH',project,"bool", facility)
            except:
                tag_data  = {'CL':"no_data"}
                bool_data = {'CL':"no_data"}    

    elif str(facility) == 'TCL_SLUDGER' :
            try:
                tag_data = get_plc_data_kep('TCL_BOOTH',project,"float", facility)
                bool_data = get_plc_data_kep('TCL_BOOTH',project,"bool", facility) 
            except:
                tag_data  = {'CL':"no_data"}
                bool_data = {'CL':"no_data"}           

    else:
            try:
                
                tag_data = get_plc_data_kep(facility,project,"float")
                
                bool_data = get_plc_data_kep(facility,project,"bool")   

            except:
              
                tag_data  = {'CL':"no_data"}
                bool_data = {'CL':"no_data"}     

   


 




    EquipmentData = {'Info_Troubleshoot':equip_L_Serializer,'Monitor':equip_T_Serializer,'Control':equip_C_Serializer,'Alert':equip_T_Serializer ,'AlertData':alert_get,'UserLevel':user_get,'tag_data':tag_data,'bool_data':bool_data}


    return EquipmentData
     

       





    


 



