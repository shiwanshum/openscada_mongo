from django.core.cache import cache
from django.conf import settings
from django.contrib.auth.models import User
from django.utils.deprecation import MiddlewareMixin
from django.contrib.auth import get_user_model
from django.contrib.auth.middleware import AuthenticationMiddleware as BaseAuthMiddleware
from django.utils.functional import SimpleLazyObject
import jwt

ONLINE_THRESHOLD = getattr(settings, 'ONLINE_THRESHOLD', 60 * 15)
ONLINE_MAX = getattr(settings, 'ONLINE_MAX', 50)


def get_user_from_token(request):
    from django.contrib.auth import get_user_model
    User = get_user_model()
    
    token = request.COOKIES.get('jwt_token')
    if not token:
        return User()
    
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
        username = payload.get('username')
        if not username:
            return User()
        
        user = User.objects.get(username=username)
        if user and user.username:
            return user
        return User()
    except jwt.ExpiredSignatureError:
        return User()
    except jwt.InvalidTokenError:
        return User()
    except User.DoesNotExist:
        return User()
    except Exception:
        return User()


class AuthenticationMiddleware(BaseAuthMiddleware):
    def process_request(self, request):
        if not hasattr(request, '_cached_user'):
            request._cached_user = get_user_from_token(request)
        request.user = request._cached_user


def get_online_now(self):
    try:
        return User.objects.filter(id__in=self.online_now_ids or [])
    except:
        return []


class OnlineNowMiddleware(MiddlewareMixin):
    """
    Maintains a list of users who have interacted with the website recently.
    Their user IDs are available as ``online_now_ids`` on the request object,
    and their corresponding users are available (lazily) as the
    ``online_now`` property on the request object.
    """

    def process_request(self, request):
        try:
            # First get the index
            uids = cache.get('online-now', [])

            # Perform the multiget on the individual online uid keys
            online_keys = ['online-%s' % (u,) for u in uids]
            fresh = cache.get_many(online_keys).keys()
            online_now_ids = []
            for k in fresh:
                try:
                    uid = k.replace('online-', '')
                    if uid and uid != 'None':
                        online_now_ids.append(uid)
                except:
                    pass

            # If the user is authenticated, add their id to the list
            # print(request.user)
            if request.user.is_authenticated:
                uid = str(request.user.pk) if request.user.pk else None
                if uid:
                    # If their uid is already in the list, we want to bump it
                    # to the top, so we remove the earlier entry.
                    if uid in online_now_ids:
                        online_now_ids.remove(uid)
                    online_now_ids.append(uid)
                    if len(online_now_ids) > ONLINE_MAX:
                        del online_now_ids[0]

            # Attach our modifications to the request object
            request.__class__.online_now_ids = online_now_ids
            request.__class__.online_now = property(get_online_now)

            # Set the new cache
            cache.set('online-%s' % (request.user.pk,), True, ONLINE_THRESHOLD)
            cache.set('online-now', online_now_ids, ONLINE_THRESHOLD)
        except Exception:
            pass
