var table = $('#p_alarm_table').DataTable({
  "paging":   true,
  "ordering": false,
  "info":     true,
  "searching": true,
  "scrollY":  '65vh',
  "scrollCollapse": true,
  "ajax": "/api/scada/alarmlog/get_current_alarm/?format=datatables",
   "responsive": true,
   "rowCallback": function( row, data, index ) {
                // console.log(data)
              if ( data.priority == "P1" )
               {
                 if (data.active == true) {
                   $('td', row).addClass('ribbon-danger');
                 }
                 else
                 {
                    $('td', row).css('background-color', "#98FB98");
                 }


               }
               else if ( data.priority == "P2" )
               {
                 if (data.active == true) {
                   $('td', row).addClass('ribbon-warning');
                      }
                   else
                   {
                      $('td', row).css('background-color', "#98FB98");
                   }


               }

               else if ( data.priority == "P3" )
               {
                 if (data.active == true) {
                   $('td', row).addClass('ribbon-success');
                      }
                   else
                   {
                      $('td', row).css('background-color', "#98FB98");
                   }

               }
               else if ( data.priority == "P4" )
               {
                 if (data.active == true) {
                   $('td', row).addClass('alert alert-info');
                      }
                   else
                   {
                      $('td', row).css('background-color', "#98FB98");
                   }

           }
           if(data.acknowledged == "Pending"){
                $('td', row).eq(9).addClass('ack');
           }
         },
   "columns": [
      // {"data":"select"},
      {  mRender : function(data, type, row) {
                  return '<div class="ribbon ribbon-corner ribbon-info marker" style="display:none;"><i class="mdi mdi-marker-check marker" ></i></div> '+row.type
                }
      },
      // { "data": "type" },
      { "data": "priority" },
      { "data": "facility" },
      { "data": "i_o" },
      { "data": "name" },
      { "data": "starttime" },
      {  mRender : function(data, type, row) {
                  if (row.endtime){
                      return row.endtime
                  }else{
                    return "Still Active"
                  }
                  }
      },
      {  mRender : function(data, type, row) {
                      if (row.endtime){
                        duration = new Date(row.endtime) - new Date(row.starttime);
                          return row.duration
                      }else{
                        return "Still Active"
                      }
                  }
      },
      {  mRender: function(data, type, row) {
        if(row.active){
          return 'YES'
        }else{
          return 'NO'
        }
            } },
      {  mRender: function(data, type, row) {
        if(row.acknowledged == 'Pending'){
          return ' <button id="'+row.id+'" class="btn btn-defaultt ">'+row.acknowledged+'</button> '
        }else{
          return row.acknowledged
        }
            }
          },
      { "data": "id" },
      {  mRender : function(data, type, row) {
                  if (row.history){
                    html = '<table>'
                            +'<thead>'
                            +'<tr>'
                            +'<th>ACKNOWLEDGED BY</th>'
                            +'<th>ACKNOWLEDGED AT</th>'
                            +'<th>ACKNOWLEDGED ACTION</th>'
                            +'</tr>'
                            +'</thead>'
                            +'<tbody>'
                    for (var i = 0; i < row.history.length; i++) {
                            html += '<tr>'
                                      +'<td>'+row.history[i].user+'</td>'
                                      +'<td>'+row.history[i].created+'</td>'
                                      +'<td>'+row.history[i].action+'</td>'
                                    +'</tr>'
                           }
                    html += '</tbody>'
                            +'</table>'
                    return html
                  }
                  else{
                      return "Not Acknowledged"
                    }
                  }
      },
     ],
   "processing": true,
   "dom": 'Bfrtip',
   "buttons": [
             { text: '<i class="fa fa-play fa-1x"></i>',
               attr:  {
                 title: 'Play',
                 id: 'play'
               },
               action: function ( e, dt, node, config ) {
                    if ( this.active(true)){
                      table.button( 1 ).active(false);
                      refresh = setInterval(function(){table.ajax.reload();},10000)
                    }
                    // this.active(false); // disable button
                  },
              "className":'btn btn-warning dt_pdf_button active',
            },
            { text: '<i class="fa fa-pause fa-1x"></i>',
              action: function ( e, dt, node, config ) {
                this.active(true);
                      if ( this.active(true)){
                        table.button( 0 ).active(false);
                        clearInterval('refresh');

                      }
                       // this.disable(); // disable button
                      },
              "className":'btn btn-default dt_print_btn'
            },

            {"extend": 'pdf', "text":'PDF     <i class="fa fa-download" aria-hidden="true"></i>',"className": 'btn btn-default dt_pdf_button'},
            {"extend": 'excel', "text":'EXCEL   <i class="mdi mdi-file-excel" aria-hidden="true"></i>',"className": 'btn btn-default dt_print_btn'},
            {"extend": 'print', "text":'PRINT   <i class="fa fa-print" aria-hidden="true"></i>',"className": 'btn btn-default dt_print_btn'},

            { text: '   <i class="mdi mdi-marker-check"></i>',
                        action: function ( e, dt, node, config ) {
                                    table.button( 0 ).active(false);
                                    clearInterval('refresh');
                                    $(".marker").show();
                                    $("#responsive-modal").modal("show");

                                    },
                        "className": 'btn btn-default dt_print_btn',
            },
          ],

 });
 var table1 = $('#hiss_alarm_table').DataTable({
  "paging":   true,
  "ordering": false,
  "info":     true,
  "searching":false,
  "scrollY":  '300',
  "scrollCollapse": true,
  "serverSide":true,
  "ajax": "/api/scada/alarmlog/get_historical_alarm/?format=datatables",
   "responsive": true,
   "rowCallback": function( row, data, index ) {
                // console.log(data)
              if ( data.priority == "P1" )
               {
                 if (data.active == true) {
                   $('td', row).addClass('ribbon-danger');
                 }
                 else
                 {
                    $('td', row).css('background-color', "#98FB98");
                 }


               }
               else if ( data.priority == "P2" )
               {
                 if (data.active == true) {
                   $('td', row).addClass('ribbon-warning');
                      }
                   else
                   {
                      $('td', row).css('background-color', "#98FB98");
                   }


               }

               else if ( data.priority == "P3" )
               {
                 if (data.active == true) {
                   $('td', row).addClass('ribbon-success');
                      }
                   else
                   {
                      $('td', row).css('background-color', "#98FB98");
                   }

               }
               else if ( data.priority == "P4" )
               {
                 if (data.active == true) {
                   $('td', row).addClass('alert alert-info');
                      }
                   else
                   {
                      $('td', row).css('background-color', "#98FB98");
                   }

           }
           if(data.acknowledged == "Pending"){
                $('td', row).eq(9).addClass('ack');
           }
         },
   "columns": [
      // {"data":"select"},
      { "data":"type", 
        mRender : function(data, type, row) {
                  return '<div class="ribbon ribbon-corner ribbon-info marker" style="display:none;"><i class="mdi mdi-marker-check marker" ></i></div> '+row.type
                }
      },
      // { "data": "type" },
      { "data": "priority" },
      { "data": "facility" },
      { "data": "i_o" },
      { "data": "name" },
      { "data": "starttime" },
      {  "data":"endtime",
        mRender : function(data, type, row) {
                  if (row.endtime){
                      return row.endtime
                  }else{
                    return "Still Active"
                  }
                  }
      },
      { "data":"duration",
        mRender : function(data, type, row) {
                      if (row.endtime){
                        duration = new Date(row.endtime) - new Date(row.starttime);
                          return row.duration
                      }else{
                        return "Still Active"
                      }
                  }
      },
      {  "data":"active",
         mRender: function(data, type, row) {
        if(row.active){
          return 'YES'
        }else{
          return 'NO'
        }
            } },
      {  "data":"acknowledged",
         mRender: function(data, type, row) {
        if(row.acknowledged == 'Pending'){
          return row.acknowledged
        }else{
          return row.acknowledged
        }
            }
          },
          // { "data": "acknowledged" },
      { "data": "id" },
      { "data":"history",
        mRender : function(data, type, row) {
                  if (row.history != ""){
                    html = '<table>'
                            +'<thead>'
                            +'<tr>'
                            +'<th>ACKNOWLEDGED BY</th>'
                            +'<th>ACKNOWLEDGED AT</th>'
                            +'<th>ACKNOWLEDGED ACTION</th>'
                            +'</tr>'
                            +'</thead>'
                            +'<tbody>'
                    for (var i = 0; i < row.history.length; i++) {
                            html += '<tr>'
                                      +'<td>'+row.history[i].user+'</td>'
                                      +'<td>'+row.history[i].created+'</td>'
                                      +'<td>'+row.history[i].action+'</td>'
                                    +'</tr>'
                           }
                    html += '</tbody>'
                            +'</table>'
                    return html
                  }
                  else{
                      return "Not Acknowledged"
                    }
                  }
      },
     ],
   "processing": true,
   "dom": 'Bfrtip',
   "buttons": [
           
            {"extend": 'pdf', "text":'PDF     <i class="fa fa-download" aria-hidden="true"></i>',"className": 'btn btn-default dt_pdf_button'},
            {"extend": 'excel', "text":'EXCEL   <i class="mdi mdi-file-excel" aria-hidden="true"></i>',"className": 'btn btn-default dt_print_btn'},
            {"extend": 'print', "text":'PRINT   <i class="fa fa-print" aria-hidden="true"></i>',"className": 'btn btn-default dt_print_btn'},
           
          ],

 });

  $('#facility').change(function(){
      
    $("#eqtab").empty()
              
       var fac_name = $("#facility").val();
            $.ajax({
            url:"/qr/maint/get_alarm_tags/"+fac_name+"/",
            type: 'GET',
            success:function (result) {
              $('#eqtab').append('<option val="">Select I/O Address</option>')
              for(var i=0;i<result.length;i++){
                $('#eqtab').append('<option value = '+result[i].tag_address+'>'+result[i].tag_address+'</option>')
    }
            },
        });
       
});



function search_filter(){
  var facility_name = $("#facility").val();
  var i_o = $("#eqtab").val();
  var start_date = $("#start_date").val();

  // post_data={
  //     'facility':facility_name,
  //     'i_o':i_o,
  //     'start_date':start_date,
  //     }
  // if(i_o==''){
  //   post_data={
  //     'facility':facility_name,
  //     'start_date':start_date,
  //   }
  // }
  // else{
  //   post_data={
  //   'facility':facility_name,
  //   'i_o':i_o,
  //   'start_date':start_date,
  //   }
  // }

  function getCookie(name) {
    var cookieValue = null;
    if (document.cookie && document.cookie != '') {
        var cookies = document.cookie.split(';');
        for (var i = 0; i < cookies.length; i++) {
            var cookie = jQuery.trim(cookies[i]);
            // Does this cookie string begin with the name we want?
            if (cookie.substring(0, name.length + 1) == (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}
var csrftoken = getCookie('csrftoken');
    function csrfSafeMethod(method) {
       return (/^(GET|HEAD|OPTIONS|TRACE)$/.test(method));
    }
    $.ajaxSetup({
        beforeSend: function(xhr, settings) {
           if (!csrfSafeMethod(settings.type) && !this.crossDomain) {
               xhr.setRequestHeader("X-CSRFToken", csrftoken);
         }
      }
});

  $.ajax({
    method:"POST",
    url:"/api/scada/alarmlog/get_historical_alarm_filter/?format=datatables",
    data:{
      // "csrfmiddlewaretoken" : "{{csrf_token}}",
      'facility':facility_name,
      'i_o':i_o,
      'start_date':start_date,
    },
   
    success:function(data){
      $("#hiss_alarm_table").DataTable().clear().destroy();
      console.log(data.data)
$('#search_filter').modal('hide')
      // $('#hiss_alarm_table').empty();
      var table1 = $('#hiss_alarm_table').DataTable({
        "paging":   true,
        "ordering": false,
        "info":     true,
        "searching":false,
        "scrollY":  '300',
        "scrollCollapse": true,
        'aaData': data.data,
      
        // "serverSide":true,
        "dom": 'Bfrtip',
        
        "retrieve":true,
         "responsive": true,
         "rowCallback": function( row, data, index ) {
                      console.log(data,'jkhf')
                    if ( data.priority == "P1" )
                     {
                       if (data.active == true) {
                         $('td', row).addClass('ribbon-danger');
                       }
                       else
                       {
                          $('td', row).css('background-color', "#98FB98");
                       }
      
      
                     }
                     else if ( data.priority == "P2" )
                     {
                       if (data.active == true) {
                         $('td', row).addClass('ribbon-warning');
                            }
                         else
                         {
                            $('td', row).css('background-color', "#98FB98");
                         }
      
      
                     }
      
                     else if ( data.priority == "P3" )
                     {
                       if (data.active == true) {
                         $('td', row).addClass('ribbon-success');
                            }
                         else
                         {
                            $('td', row).css('background-color', "#98FB98");
                         }
      
                     }
                     else if ( data.priority == "P4" )
                     {
                       if (data.active == true) {
                         $('td', row).addClass('alert alert-info');
                            }
                         else
                         {
                            $('td', row).css('background-color', "#98FB98");
                         }
      
                 }
                 if(data.acknowledged == "Pending"){
                      $('td', row).eq(9).addClass('ack');
                 }
               },
         "columns": [
            { "mydata":"type", 
              mRender : function(data, type, row) {
                        return '<div class="ribbon ribbon-corner ribbon-info marker" style="display:none;"><i class="mdi mdi-marker-check marker" ></i></div> '+row.type
                      }
            },
            { "data": "priority"},
            { "data": "facility" },
            { "data": "i_o" },
            { "data": "name" },
            { "data": "starttime" },
            {  "data":"endtime",
              mRender : function(data, type, row) {
                        if (row.endtime){
                            return row.endtime
                        }else{
                          return "Still Active"
                        }
                        }
            },
            { "data":"duration",
              mRender : function(data, type, row) {
                            if (row.endtime){
                              duration = new Date(row.endtime) - new Date(row.starttime);
                                return row.duration
                            }else{
                              return "Still Active"
                            }
                        }
            },
            {  "data":"active",
               mRender: function(data, type, row) {
              if(row.active){
                return 'YES'
              }else{
                return 'NO'
              }
                  } },
            {  "data":"acknowledged",
               mRender: function(data, type, row) {
              if(row.acknowledged == 'Pending'){
                return row.acknowledged
              }else{
                return row.acknowledged
              }
                  }
                },
                // { "data": "acknowledged" },
            { "data": "id" },
            { "data":"history",
              mRender : function(data, type, row) {
                        if (row.history != ""){
                          html = '<table>'
                                  +'<thead>'
                                  +'<tr>'
                                  +'<th>ACKNOWLEDGED BY</th>'
                                  +'<th>ACKNOWLEDGED AT</th>'
                                  +'<th>ACKNOWLEDGED ACTION</th>'
                                  +'</tr>'
                                  +'</thead>'
                                  +'<tbody>'
                          for (var i = 0; i < row.history.length; i++) {
                                  html += '<tr>'
                                            +'<td>'+row.history[i].user+'</td>'
                                            +'<td>'+row.history[i].created+'</td>'
                                            +'<td>'+row.history[i].action+'</td>'
                                          +'</tr>'
                                 }
                          html += '</tbody>'
                                  +'</table>'
                          return html
                        }
                        else{
                            return "Not Acknowledged"
                          }
                        }
            },
           ],
         "processing": true,
         "buttons": [
                
                  {"extend": 'pdf', "text":'PDF     <i class="fa fa-download" aria-hidden="true"></i>',"className": 'btn btn-default dt_pdf_button'},
                  {"extend": 'excel', "text":'EXCEL   <i class="mdi mdi-file-excel" aria-hidden="true"></i>',"className": 'btn btn-default dt_print_btn'},
                  {"extend": 'print', "text":'PRINT   <i class="fa fa-print" aria-hidden="true"></i>',"className": 'btn btn-default dt_print_btn'},
                
                ],
      
       });
     }
    })
};
  $('#p_alarm_table').on('click', 'button', function () {
    var id =$(this).attr('id')
    var parentRow = $(this).closest('tr')
 
    var rowData = table.row( parentRow ).data();
    // console.log(rowData,id);
    // for (var i = 0; i < rowData.length; i++) {
    //   alert(rowData);
    // }
    table.button( 0 ).active( false );
      clearInterval('refresh');
      $('#alarm-log-modal').modal("show");
      // $('#log_id').val(id)
     
      var log = $("#log_id").val(id);
      
      var i_o_defined =$("#i_o").val(rowData.i_o); //getting i_o_id of row from array of alarm log data
      var priority_defined =$("#priority").val(rowData.priority);
      var zone_defined =$("#zone").val(rowData.zone);
      var text = $('#a_t').val(rowData.name);

      // if(rowData.active){
      //              var lable = $('#text').val(rowData.active);
         // div.innerHTML += 'Inactive';
      // }
      // else{
      //   var lable = $('#text').val("Inactive");
        // var div = document.getElementById('text');
         // div.innerHTML += 'Active';
      // }
      // var text = $('#a_t').val($(this).closest('tr').children()[4].textContent).val();
  });


  $('#example23').DataTable({

    // "ordering": false,
   dom: 'Bfrtip',
  buttons: [
          {  text: 'ADD ALARM <i class="mdi mdi-plus"></i>',
                      action: function ( e, dt, node, config ) {
                                    $('#myModal').modal('show')
                                  },
                      "className": 'btn btn-default dt_print_btn',},

              {  text: 'ADD ALARM BY CSV <i class="mdi mdi-plus"></i>',
              action: function ( e, dt, node, config ) {
                            $('#mycsvmodal').modal('show')
                          },
              "className": 'btn btn-default dt_print_btn',},
]
  });
