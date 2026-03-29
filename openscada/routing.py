# from django.urls import re_path
# from channels.routing import ProtocolTypeRouter, URLRouter
# from channels.auth import AuthMiddlewareStack
# from channels.security.websocket import AllowedHostsOriginValidator, OriginValidator
# from api.alerts import NoseyConsumer, ChatConsumer

# application = ProtocolTypeRouter({
#     # Empty for now (http->django views is added by default)
#     'websocket': AllowedHostsOriginValidator(
#         AuthMiddlewareStack(
#             URLRouter(
#                 [
#                     # re_path(r'^chat/(?P<username>[\w.@+-]+)', ChatConsumer),
#                     # re_path(r"^", NoseyConsumer),


#                 ]
#             )
#         )
#     )

# })
