from data_logs.models import EquipmentDataLog
import django_filters

class TableFilter(django_filters.FilterSet):
    logged_at = django_filters.DateFromToRangeFilter()
    class Meta:
        model = EquipmentDataLog
        fields = ['logged_at']


class EquipmentDataLogFilter(django_filters.FilterSet):
    logged_at = django_filters.DateFromToRangeFilter()
    class Meta:
        model = EquipmentDataLog
        fields = ['logged_at']