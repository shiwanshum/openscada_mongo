import psycopg2
import time,threading
import datetime, requests
from Trends.models import Trends, TrendsData
import json


def run():

    trends = Trends.objects.all()
    for trend in trends:
        try:
            req_data = requests.get('https://192.162.2.122:39320/iotgateway/read/?ids=TSS.TSS1.'+str(trend.fac_name)+'.'+str(trend.fac_tag_add), verify=False)
            response =(json.loads(req_data.text))
            print(str(response['readResults'][0]['v'])+ "_" +str(trend.fac_name))
            trend_data = TrendsData()
            trend_data.facility = trend
            trend_data.tag_name = trend.fac_tag_name
            trend_data.data = round(response['readResults'][0]['v'],2)
            trend_data.save()
        except Exception as e:
            pass

    threading.Timer(0.001, run).start()
