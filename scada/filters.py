from scada.models import alarmlog
import django_filters

class AlarmLogFilter(django_filters.FilterSet):
    logged_at = django_filters.DateFromToRangeFilter()
    class Meta:
        model = alarmlog
        fields = ['starttime']