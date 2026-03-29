from celery import shared_task
from django.core.mail import EmailMessage, EmailMultiAlternatives
import json, requests, datetime, csv
from reports.models import consumptionReport

@shared_task    
def email_notification():
    url = "https://192.168.1.253:39320/iotgateway/read/?"
    subject, from_email, to = 'I-TIPS Alert For ', 'from@example.com', 'to@example.com'
    text_content = 'This is auto generated plant consumption report.'
    html_content = '<table><tr><th></th></tr><tr></tr></table>'
    data_objects = consumptionReport.objects.all()
    tags_ids = []
    for data_object in data_objects:
        tags_ids.append(data_object.tag_address)
    
    tags_list = ["ids="+tag_id for tag_id in tags_ids]
    
    final = [tags_list[i * 99:(i + 1) * 99] for i in range((len(tags_list) + 99 - 1) // 99 )]
    final_resp = []
    for i in final:
        tag_id_string = "&".join(i)
        try:
            req = requests.get(url+tag_id_string, verify=False).text
            if req:
                response = json.loads(req)
        except:
            pass        
    for res_data in response:
        html_content += '<tr><td></td></tr>'



    msg = EmailMultiAlternatives(subject, text_content, from_email, [to])
    msg.attach_alternative(html_content, "text/html")
    msg.send()
    subject = 'I-TIPS Alert For ' + fac_name    
    print(f"Message: {message}") 
