from django.core.mail import EmailMessage
from configuration.models import PlantAlertConfiguration, Tag
from Trends.models import Trends
import requests, json, threading, datetime
from  accounts.models import UserProfile
import requests

# array =
min_array = []
max_array = []

url = "https://www.fast2sms.com/dev/bulk"


headers = {'cache-control': "no-cache"}




def run():
    receiver = []
    receivers_array_mobile = []
    for receivers in UserProfile.objects.filter(level="level_1"):
        receiver.append(receivers.email,)
        receivers_array_mobile.append(receivers.phone,)
    add = Tag.objects.get(id=1)
    i_os = Trends.objects.all()
    for i_o in i_os:
        try:
            print("checking.......")
            booth_in_temp_id = requests.get('https://'+add.server+':39320/iotgateway/read/?ids=TSS.TSS1.'+i_o.fac_name+'.'+i_o.fac_tag_add, verify=False)
            # booth_in_temp_id = requests.get('https://'+add.server+':39320/iotgateway/read/?ids=TSS.TSS1.AsuTrend.D350', verify=False)
            response =(json.loads(booth_in_temp_id.text))
            data =  round((response['readResults'][0]['v']),2)
            print(data)
            print(i_o.fac_tag_add)
            array = ['mmishra@taikishaindia.com', 'rnayal@taikishaindia.com', ]
            range_email = PlantAlertConfiguration.objects.get(fac_io__fac_tag_add=i_o.fac_tag_add)
            print("Min_array = " + str(min_array))

            if data < float(range_email.minimum) and i_o.fac_tag_add not in min_array: 
                print("condition is true")
                min_array.append(i_o.fac_tag_add,)
                email = EmailMessage('OpenSCADA Alert For ' + i_o.fac_name,  range_email.name + ' goes below the defined ranges at '+ str(datetime.datetime.now()) +' that may cause some issue to ' + range_email.zone_of_facility.facility_name + '\n \n Thanks & Regards \n OpenSCADA Support', 'OpenSCADA Support <vpanda@taikishaindia.com>' , receiver)
                email.send()
                numbers = ",".join(receivers_array_mobile)
                querystring = {"authorization":"MC8FPN15lZXwubKd6TnOLpsqoV9rUHBIciERzJmhSWtGjfY2e3PxKVAo6mSRjIlQd7OnhD2r3H1uZMtk","sender_id":"TSSSUP","message":'OpenSCADA Alert For ' + i_o.fac_name +''+  range_email.name + ' goes below the defined ranges at '+ str(datetime.datetime.now()) +' that may cause some issue to ' + range_email.zone_of_facility.facility_name + '\n \n Thanks & Regards \n OpenSCADA Support',"language":"english","route":"p","numbers":numbers}
                result=requests.request("GET", url, headers=headers, params=querystring) 
                print(result.text)   
                
                print("Mail send")

            # print("max_array = " + str(max_array))    
            elif data > float(range_email.maximum) and i_o.fac_tag_add not in max_array: 
                max_array.append(i_o.fac_tag_add,)
                email = EmailMessage('OpenSCADA Alert For ' + i_o.fac_name,  i_o.fac_name + ' goes above the defined ranges at '+ str(datetime.datetime.now()) +' that may cause some issue to ' + range_email.zone_of_facility.facility_name + '\n \n Thanks & Regards \n OpenSCADA Support', 'OpenSCADA Support <vpanda@taikishaindia.com>' , receiver)
                email.send()
                numbers = ",".join(receivers_array_mobile)
                querystring = {"authorization":"MC8FPN15lZXwubKd6TnOLpsqoV9rUHBIciERzJmhSWtGjfY2e3PxKVAo6mSRjIlQd7OnhD2r3H1uZMtk","sender_id":"TSSSUP","message":'OpenSCADA Alert For ' + i_o.fac_name +' '+  i_o.fac_name + ' goes above the defined ranges at '+ str(datetime.datetime.now()) +' that may cause some issue to ' + range_email.zone_of_facility.facility_name + '\n \n Thanks & Regards \n OpenSCADA Support',"language":"english","route":"p","numbers":numbers}
                result=requests.request("GET", url, headers=headers, params=querystring) 
                print(result.text)   


            elif data in range(float(range_email.minimum), float(range_email.maximum)):
                max_array.remove(i_o.fac_tag_add)
                min_array.remove(i_o.fac_tag_add)
                print("data in range....")
        except:
            pass

    threading.Timer(0.001, run).start()        
