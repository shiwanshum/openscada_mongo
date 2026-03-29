from configuration.models import KepwareModel

def run():
    kepware_data=KepwareModel()
    kepware_data.iot_license = "IOT"
    kepware_data.mitsubishi_license = "Mit_L"
    kepware_data.ip_address = "192.168.1.253:39320"
    kepware_data.save()