from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
from django.conf import settings
import logging
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from django.contrib.auth.models import User
# from accounts.models import LoginData
import datetime

# 
# login_data = LoginData()
@receiver(user_logged_in, sender=User)
def sig_user_logged_in(sender,user, request, **kwargs):
    # logger = logging.getLogger(__name__)
    # logger.info("user logged in: %s at %s" % (user, request.META['REMOTE_ADDR']))
    # print(user , request.META['REMOTE_ADDR'])
    # print(user)
    # name = user
    # print(name)
    host_addr = request.META['HTTP_USER_AGENT']
    host_addr_spl = host_addr[13:44]
    channel_layer = get_channel_layer()
    # ip_addr = request.META['HTTP_X_FORWARDED_FOR']
    # ip_addr = request.META['REMOTE_ADDR']
    # async_to_sync(channel_layer.group_send)(
    #     "gossip",{
    #         "type":"user.gossip",
    #         "event":"New User",
    #         "id":user.id,
    #         "firstname":user.first_name,
    #         "lastname":user.last_name,
    #         "host":host_addr_spl,
    #         # "ip":ip_addr,
    #         "logged_in": True
    #     }
    # )
    # username = user.first_name + ' ' + user.last_name
    
    # login_data.user_name = username
    # login_data.user_ip = ip_addr
    # login_data.user_login_time= str(datetime.datetime.now())
    # login_data.user_device = host_addr_spl
    # login_data.save()
    # return user


@receiver(user_logged_out, sender=User)
def sig_user_logged_out(sender,user, request, **kwargs):
    print("byesss")
    # logger = logging.getLogger(__name__)
    # logger.info("user logged in: %s at %s" % (user, request.META['REMOTE_ADDR']))
    # print(user , request.META['REMOTE_ADDR'])
    # print(user)
    # name = user
    # print(name)
    # host_addr = request.META['HTTP_USER_AGENT']
    # host_addr_spl = host_addr[13:44]
    channel_layer = get_channel_layer()
    # ip_addr = request.META['REMOTE_ADDR']
    # ip_addr = request.META['HTTP_X_FORWARDED_FOR']
    # async_to_sync(channel_layer.group_send)(
    #     "logged_out",{
    #         "type":"user.logged_out",
    #         "event":"New User",
    #         "id":user.id,
    #         "firstname":user.first_name,
    #         "lastname":user.last_name,
    #         "host":host_addr_spl,
    #         # "ip":ip_addr,
    #         "logged_in": False

    #     }
    # )






