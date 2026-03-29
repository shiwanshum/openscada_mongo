from django.apps import AppConfig

class DataLogsConfig(AppConfig):
    name = 'data_logs'

    def ready(self):
        super(DataLogsConfig, self).ready()




   
