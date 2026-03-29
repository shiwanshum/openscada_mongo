import asyncio
import json
from django.contrib.auth import get_user_model
from channels.consumer import AsyncConsumer
from channels.generic.websocket import AsyncJsonWebsocketConsumer, JsonWebsocketConsumer
from channels.db import database_sync_to_async
from accounts.models import *
import datetime


user_log_id = []
login_data = LoginData()
class ChatConsumer(AsyncConsumer):

    # async def websocket_connect(self, event):
    #     print("connected", event)
    #     await self.send({
    #         "type":"websocket.accept"
    #     })
    #     other_user =  self.scope['url_route']['kwargs']['username']
    #     me = self.scope['user']
    #     print(other_user, me)
    #     thread_obj = await self.get_thread(me, other_user)
    #     self.thread_obj = thread_obj
    #     print(thread_obj)
    #     chat_room = f"thread_{thread_obj.id}"
    #     self.chat_room = chat_room
    #     await self.channel_layer.group_add(chat_room, self.channel_name)
    #     # await asyncio.sleep(10)

        
    # async def websocket_receive(self, event):
    #     print("recieve", event)
    #     front_text = event.get('text', None)
    #     if front_text is not None:
    #         loaded_data = json.loads(front_text)
    #         msg = loaded_data.get('message')
    #         print(msg)
    #         user = self.scope['user']
    #         username ='default'
    #         if user.is_authenticated:
    #             username = user.username
    #         myResponse = {
    #             'message':msg,
    #             'username':username
    #         } 
    #         await self.create_chat_message(user, msg)
    #         await self.channel_layer.group_send(
    #             self.chat_room, 
    #             {
    #             "type":"chat_message", 
    #             "text": json.dumps(myResponse)
            # })
            
    async def websocket_connect(self, event):
        await self.send({
            "type":"websocket.accept"
        })
        other_user =  self.scope['url_route']['kwargs']['username']
        print("Web Socket Connect ###############################")
        print(other_user)
        print("Web Socket user printed ###############################")

        me = self.scope['user']
        thread_obj = await self.get_thread(me, other_user)
        self.thread_obj = thread_obj
        chat_room = f"thread_{thread_obj.id}"
        self.chat_room = chat_room
        await self.channel_layer.group_add(chat_room, self.channel_name)

        
    async def websocket_receive(self, event):
        front_text = event.get('text', None)
        
        if front_text is not None:
            loaded_data = json.loads(front_text)
            msg = loaded_data.get('message')
            to = loaded_data.get('to')
            print("*****************----------to-----------********")
            print(loaded_data.get('id'))
            print("*****************----------to-----------********")
            user = self.scope['user']
            thread_id = loaded_data.get('id')
            username ='default'
            if user.is_authenticated:
                username = user.username
            if msg is not None: 
                myResponse = {
                    'message':msg,
                    'username':username,
                    'id': thread_id,
                    'to':to
                } 
                # print()
                await self.create_chat_message(user, msg)
                await self.channel_layer.group_send(
                    self.chat_room, 
                    {
                    "type":"chat_message", 
                    "text": json.dumps(myResponse)
                })
                await asyncio.sleep(1)
            
    async def chat_message(self, event):
        await self.send({
            "type":"websocket.send", 
            "text": event['text']
        })  
        
          

    async def websocket_disconnect(self, event):
        print("disconnected", event)        

    @database_sync_to_async
    def get_thread(self, user, other_user):
        return Thread.objects.get_or_new(user, other_user)[0]    

    @database_sync_to_async
    def create_chat_message(self, me,  msg):
        thread_obj = self.thread_obj
        return ChatMessage.objects.create(thread=thread_obj, user=me, message=msg)      



class NoseyConsumer(AsyncJsonWebsocketConsumer):
    

    async def connect(self):
        await self.accept()
        await self.channel_layer.group_add("gossip", self.channel_name)
        await self.channel_layer.group_add("logged_out", self.channel_name)
        me = self.scope['user']
        thread_obj = await self.get_thread(me)
        self.thread_obj = thread_obj
        chat_room = f"thread_{thread_obj.id}"
        self.chat_room = chat_room
        await self.channel_layer.group_add(chat_room, self.channel_name)
        print("thread on base ", thread_obj)
       
        

    async def disconnect(self, event):
        await self.channel_layer.group_discard("gossip", self.channel_name)
        await self.channel_layer.group_discard("logged_out", self.channel_name)
        

   

    async def user_gossip(self, event):
        await self.send_json(event)
        username = event['firstname'] + ' ' + event['lastname']
        logged_in_user = UserProfile.objects.get(user__id=event['id'])
        logged_in_user.logged_in = True
        logged_in_user.save() 
        user_id_logged = LoginData.objects.create(user_name=username , user_ip=event['ip'] , user_login_time=str(datetime.datetime.now()) , user_device=event['host'])
        self.user_id_logged = user_id_logged.id
        user_log_id.append(user_id_logged.id)

    async def user_logged_out(self, event):
        await self.send_json(event)
        username = event['firstname'] + ' ' + event['lastname']
        user_log = LoginData.objects.get(id=self.user_id_logged)
        user_log.user_logout_time = str(datetime.datetime.now())
        user_log.save()
        logged_in_user = UserProfile.objects.get(user__id=event['id'])
        logged_in_user.logged_in = False
        logged_in_user.save() 

    @database_sync_to_async
    def get_thread(self, user):
        # user = User.objects.get(id=event['id'])
        return Thread.objects.by_user(user)[0]        

   





