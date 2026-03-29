from django.urls import re_path, include
from scada import views
from rest_framework import routers

router = routers.DefaultRouter()
router.include_format_suffixes = False
router.register(r'alarmlogapi', views.CurrentAlarmsViewSet),
router.register(r'userslogapi', views.UsersAlarmLogViewSet)


app_name = "scada"

urlpatterns = [
   re_path(r'^', include(router.urls)) ,
   re_path(r'^alarmlog/$', views.alarmLog,name='AlarmLog'),
   re_path(r'^logs/$', views.GetAlarmLog, name='GetAlarmLog'),
   re_path(r'^conveyor/$', views.conveyor, name='conveyor'),
   re_path(r'^emer_conveyor/$', views.emer_conveyor, name='emer_conveyor'),
   re_path(r'^plb_conveyor/$', views.plb_conveyor, name='plb_conveyor'),
   re_path(r'^plc_conveyor/$', views.plc_conveyor, name='plc_conveyor'),
   re_path(r'^sheetmetal_layout/$', views.sheetmetal_layout, name='sheetmetal_layout'),
   re_path(r'^chassisline_layout/$', views.chassisline_layout, name='chassisline_layout'),
   re_path(r'^HistoricAlarm/$', views.HistoricAlarm, name='HistoricAlarm'),
   # re_path(r'^PlantOverview/$', views.PlantOverview,name='PlantOverview'),
   re_path(r'^sml_oven/$', views.sml_oven,name='sml_oven'),
   re_path(r'^sml_pretreatment/$', views.sml_pretreatment,name='sml_pretreatment'),
   re_path(r'^sml_edoverview/$', views.sml_edoverview,name='sml_edoverview'),
   re_path(r'^tcl_asu/$', views.tcl_asu,name='tcl_asu'),
   re_path(r'^tcl_sludger/$', views.tcl_sludger,name='tcl_sludger'),
   re_path(r'^tcl_booth/$', views.tcl_booth,name='tcl_booth'),
   re_path(r'^tcl_topoven/$', views.tcl_topoven,name='tcl_topoven'),
   re_path(r'^chassis_dry_oven/$', views.chassis_dry_oven,name='chassis_dry_oven'),
   re_path(r'^chassis_top_coat_oven/$', views.chassis_top_coat_oven,name='chassis_top_coat_oven'),
   re_path(r'^chassis_line_asu/$', views.chassis_line_asu,name='chassis_line_asu'),
   re_path(r'^chassis_line_sludger/$', views.chassis_line_sludger,name='chassis_line_sludger'),
   re_path(r'^chassis_pt/$', views.chassis_pt,name='chassis_pt'),
   re_path(r'^chassis_booth/$', views.chassis_booth,name='chassis_booth'),
   re_path(r'^graphics_design/$', views.graphics_design,name='graphics_design'),
   re_path(r'^get_plc_process_data/(?P<project_name>[\w\-]+)/$', views.get_plc_process_data,name='get_plc_process_data'),
   re_path(r'^paint-area/$', views.andon_paint_area,name='andon_paint_area'),
   re_path(r'^mar-1/$', views.andon_mar1,name='andon_mar1'),
   re_path(r'^mar-2/$', views.andon_mar2,name='andon_mar2'),
   re_path(r'^faf-1/$', views.andon_faf1,name='andon_faf1'),
   re_path(r'^faf-2/$', views.andon_faf2,name='andon_faf2'),
   re_path(r'^ro_sys/$', views.RO_LAYOUT,name='RO_System'),
   re_path(r'^uf_sys/$', views.UF_LAYOUT,name='UF_System'),
   re_path(r'^dm_sys/$', views.DM_LAYOUT,name='DM_System'),
   re_path(r'^dm_sys_pg2/$', views.DM_LAYOUT2,name='DM_System2'),
   re_path(r'^consumption/$', views.Consumption,name='consumption'),
]
