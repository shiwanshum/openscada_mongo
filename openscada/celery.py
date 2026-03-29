from __future__ import absolute_import, unicode_literals
import os
from celery import Celery
from celery.schedules import crontab 

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'openscada.settings')

celery_app = Celery('openscada')
celery_app.config_from_object('django.conf:settings', namespace='CELERY')
celery_app.conf.beat_schedule = {  
    'mail-every-day': {  
        'task': 'demo_app.tasks.email_notification',  
        'schedule': crontab(hour=17, minute=30)  
       
    },  
}  
celery_app.conf.timezone = 'Asia/Kolkata'  

celery_app.autodiscover_tasks()


@celery_app.task(bind=True)
def debug_task(self):
    print('Request: {0!r}'.format(self.request))