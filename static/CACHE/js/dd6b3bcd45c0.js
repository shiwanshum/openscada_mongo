;var table=$('#p_alarm_table').DataTable({"paging":false,"ordering":false,"info":true,"searching":false,"scrollY":'65vh',"scrollCollapse":true,"ajax":{"url":"/logs/","type":"GET","dataSrc":"user_data",},"responsive":true,"rowCallback":function(row,data,index){if(data.priority=="P1")
{if(data.active==true){$('td',row).addClass('ribbon-danger');}
else
{$('td',row).css('background-color',"#98FB98");}}
else if(data.priority=="P2")
{if(data.active==true){$('td',row).addClass('ribbon-warning');}
else
{$('td',row).css('background-color',"#98FB98");}}
else if(data.priority=="P3")
{if(data.active==true){$('td',row).addClass('ribbon-success');}
else
{$('td',row).css('background-color',"#98FB98");}}
else if(data.priority=="P4")
{if(data.active==true){$('td',row).addClass('alert alert-info');}
else
{$('td',row).css('background-color',"#98FB98");}}
if(data.acknowledged=="Pending"){$('td',row).eq(9).addClass('ack');}},"columns":[{mRender:function(data,type,row){return'<div class="ribbon ribbon-corner ribbon-info marker" style="display:none;"><i class="mdi mdi-marker-check marker" ></i></div> '+row.type}},{"data":"priority"},{"data":"zone"},{"data":"i_o"},{"data":"name"},{"data":"starttime"},{mRender:function(data,type,row){if(row.endtime){return row.endtime}else{return"Still Active"}}},{mRender:function(data,type,row){if(row.endtime){duration=new Date(row.endtime)-new Date(row.starttime);return row.duration}else{return"Still Active"}}},{mRender:function(data,type,row){if(row.active){return'YES'}else{return'NO'}}},{mRender:function(data,type,row){if(row.acknowledged=='Pending'){return' <button class="btn btn-defaultt ">'+row.acknowledged+'</button> '}else{return row.acknowledged}}},{"data":"id"},{mRender:function(data,type,row){if(row.history){html='<table>'
+'<thead>'
+'<tr>'
+'<th>ACKNOWLEDGED BY</th>'
+'<th>ACKNOWLEDGED AT</th>'
+'<th>ACKNOWLEDGED ACTION</th>'
+'</tr>'
+'</thead>'
+'<tbody>'
for(var i=0;i<row.history.length;i++){html+='<tr>'
+'<td>'+row.history[i].user__first_name+'</td>'
+'<td>'+row.history[i].created+'</td>'
+'<td>'+row.history[i].action+'</td>'
+'</tr>'}
html+='</tbody>'
+'</table>'
return html}
else{return"Not Acknowledged"}}},],"processing":true,"dom":'Bfrtip',"buttons":[{text:'<i class="fa fa-play fa-1x"></i>',attr:{title:'Play',id:'play'},action:function(e,dt,node,config){if(this.active(true)){table.button(1).active(false);refresh=setInterval(function(){table.ajax.reload();},5000)}},"className":'btn btn-warning dt_pdf_button active',},{text:'<i class="fa fa-pause fa-1x"></i>',action:function(e,dt,node,config){this.active(true);if(this.active(true)){table.button(0).active(false);clearInterval(refresh);}},"className":'btn btn-default dt_print_btn'},{text:'   <i class="mdi mdi-chart-bar"></i>',action:function(e,dt,node,config){window.location='/useralarmlog/'},"className":'btn btn-default dt_print_btn'},{"extend":'pdf',"text":'PDF     <i class="fa fa-download" aria-hidden="true"></i>',"className":'btn btn-default dt_pdf_button'},{"extend":'excel',"text":'EXCEL   <i class="mdi mdi-file-excel" aria-hidden="true"></i>',"className":'btn btn-default dt_print_btn'},{"extend":'print',"text":'PRINT   <i class="fa fa-print" aria-hidden="true"></i>',"className":'btn btn-default dt_print_btn'},{text:'   <i class="mdi mdi-marker-check"></i>',action:function(e,dt,node,config){table.button(0).active(false);clearInterval(refresh);$(".marker").show();$("#responsive-modal").modal("show");},"className":'btn btn-default dt_print_btn',},],});$(document).ready(function(){$.fn.dataTable.ext.errMode='throw';if(table.button(0).active(true)){refresh=setInterval(function(){table.ajax.reload();},5000);}
$('#his_alarm_table').DataTable({pageLength:15,});});$('#p_alarm_table').on('click','button',function(){var parentRow=$(this).closest('tr').prev()[0];var rowData=table.row(parentRow).data();console.log(Object.keys(rowData));for(var i=0;i<rowData.length;i++){alert(rowData);}
table.button(0).active(false);clearInterval(refresh);$('#alarm-log-modal').modal("show");var log=$("#log_id").val(rowData.id);var i_o_defined=$("#i_o").val(rowData.i_o);var priority_defined=$("#priority").val(rowData.priority);var zone_defined=$("#zone").val(rowData.zone);var text=$('#a_t').val(rowData.name);if(rowData.active){var lable=$('#text').val(rowData.active);}
else{var lable=$('#text').val("Inactive");}});$('#example23').DataTable({dom:'Bfrtip',buttons:[{text:'ADD ALARM <i class="mdi mdi-plus"></i>',action:function(e,dt,node,config){$('#myModal').modal('show')},"className":'btn btn-default dt_print_btn',},{text:'ADD ALARM BY CSV <i class="mdi mdi-plus"></i>',action:function(e,dt,node,config){$('#mycsvmodal').modal('show')},"className":'btn btn-default dt_print_btn',},]});