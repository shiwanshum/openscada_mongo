date1 = []
ret_temp = []
ins_temp = []
supp = []


function getdetails(slug) {
   $(".m_table").empty()
   $(".sp_table").empty()
   $(".a_table").empty()
   $("#smslevel").empty()
   $("#emailLevel").empty()
   $("#smslevel").html('<option value="">LEVELS</option>')
   $("#emailLevel").html('<option value="">LEVELS</option>')
   //  alert("checkkkkk")
   //  var equip = which_equip;
   //  var type = '';
    $.ajax({
       type: "GET",
       url: "/api/scada/PreTreatmentOverview/"+slug+"/",
       success: function (data) {
          $( "#oven" ).empty();
          console.log(data);
         
          if(data.Info_Troubleshoot.equip_type == "DAMPER" || data.Info_Troubleshoot.equip_type == "INDICATOR"){
             
             $("h5#headingOne").hide();
             $("#Alert").hide();
             $("#create_ccv").hide();
             $("h5#headingFive").hide();
             $("#delete_ccv").hide();
             $("#equip_maint").removeAttr('class').addClass('col-xs-12 col-sm-12 col-md-12 col-lg-12 col-xl-12');
             $("#analysiss").hide();
            }
            else{
               $("h5#headingOne").show();
               $("#Alert").show(); 
               $("h5#headingFive").show();          
               $("#create_ccv").show().removeAttr('class').addClass('col-xs-4 col-sm-4 col-md-4 col-lg-4 col-xl-4');
               $("#delete_ccv").show().removeAttr('class').addClass('col-xs-4 col-sm-4 col-md-4 col-lg-4 col-xl-4')
               $("#equip_maint").removeAttr('class').addClass('col-xs-4 col-sm-4 col-md-4 col-lg-4 col-xl-4')
             }
          if(data.Info_Troubleshoot.equip_type == "DETECTOR"){
             
             $("#delete_ccv").removeAttr('class').addClass('col-xs-3 col-sm-3 col-md-3 col-lg-3 col-xl-3');
             $("#equip_maint").removeAttr('class').addClass('col-xs-3 col-sm-3 col-md-3 col-lg-3 col-xl-3');
             $("#create_ccv").removeAttr('class').addClass('col-xs-3 col-sm-3 col-md-3 col-lg-3 col-xl-3');
            
            }
            
          if(data.Info_Troubleshoot.analysis == "False"){
            console.log(data.Info_Troubleshoot.analysis);
            
            $("#analysiss").hide();
            
         }
         else{
           console.log(data.Info_Troubleshoot.analysis);
           $("#analysiss").show();

         }
         for(var i=0; i<data.Monitor.length; i++){

            for(var x=0; x<data.tag_data.length; x++){
              
               

               if(data.Monitor[i].tag_address == data.tag_data[x].tag_data){
               
                  console.log(data.tag_data[x].value,"))))))))");
                  $(".m_table").append('<tbody><tr><td>'+data.Monitor[i].tag_description+'</td><td id='+data.Monitor[i].tag_address+'>'+data.tag_data[x].value+'</td></tr></tbody>')
                  setInterval(function(){
                  $.ajax({
                     type: "GET",
                     url: "/api/scada/PreTreatmentOverview/"+slug+"/",
                     success: function (data) {
                     for(var i=0; i<data.Monitor.length; i++){

                        for(var x=0; x<data.tag_data.length; x++){
                          
                           
                           if(data.Monitor[i].tag_address == data.tag_data[x].tag_data){
                              $("#"+data.Monitor[i].tag_address).html(data.tag_data[x].value)

                             
                             
                        }
            
                        }
            
                    
                  }
                     }

       
                  });
               }, 2000);
              
                 
            }

            }

         if(data.Monitor[i].control_type == "WRITE"){

            $(".sp_table").append('<tbody><tr><td id="tag_des">'+data.Monitor[i].tag_description+'</td><td><input id="values_pt" style="width: 58px; padding: 1px;" type="text" value ="25.00" /></td><td><button type="button" class="btn btn-success" onclick="myFunction()">update</button></td></tr></tbody>')
            // set_point()
            
         }
         // else{
         //    alert("hiiiiii")
         // }
      
          
        
      }
      $(".m_table").append('<tbody><tr><td>TOTAL BREAKDOWN HOURS</td><td>'+data.Info_Troubleshoot.total_breakdown_hours+'</td></tr></tbody>')
      $(".m_table").append('<tbody><tr><td>TOTAL HEALTHY HOURS</td><td>'+data.Info_Troubleshoot.total_healthy_hours+'</td></tr></tbody>')
      
      for(var i=0; i<data.Alert.length; i++){
          
         if(data.Alert[i].control_type == "READ" && data.Alert[i].data_type == "float"){
            
            $(".a_table").append('<tbody>'
            +'<tr>'
            +'<td class="tag_desc1" style="cursor:pointer;" onclick=alertFunction(\"'+data.Alert[i].tag_slug+'",\"'+data.Alert[i].data_type+'")>'+data.Alert[i].tag_description+'</td>'
            +'<td>15.00</td>'
            +'<td><input class="alert1" type="checkbox" name="check" disabled onclick="alertCheckbox((\''+data.Alert[i].tag_description+'\',,\"'+data.Alert[i].data_type+'"))" id="'+data.Alert[i].tag_description+'" value="'+data.Alert[i].tag_description+'" /></td>'
            +'</tr>'
            +'</tbody>')
            // tag_data = data.Alert[i].tag_description
            // console.log(tag_data)
         }
         if(data.Alert[i].control_type == "READ" && data.Alert[i].data_type == "bool"){
            
            $(".a_table").append('<tr>'
            +'<td class="tag_desc1" style="cursor:pointer;" onclick=alertFunction(\"'+data.Alert[i].tag_slug+'",\"'+data.Alert[i].data_type+'")>'+data.Alert[i].tag_description+'</td>'
            +'<td>On/Off</td>'
            +'<td><input class="alert1" type="checkbox" name="check" disabled onclick="alertCheckbox((\''+data.Alert[i].tag_description+'\',,\"'+data.Alert[i].data_type+'"))" id="'+data.Alert[i].tag_description+'" value="'+data.Alert[i].tag_description+'" /></td>'
            +'</tr>'
            )
            // tag_data = data.Alert[i].tag_description
            // console.log(tag_data)
         }

         for(var j=0; j<data.AlertData.length; j++){

            if(data.AlertData[j].tag_description == data.Alert[i].tag_description){
                   $("input[value='"+data.Alert[i].tag_description+"']").prop('disabled',false)
                  $("input[value='"+data.Alert[i].tag_description+"']").prop('checked',true)

                  
                  
            }
           

         }

             
      }
       
      for(var k=0; k<data.UserLevel.length; k++){
         $("#smslevel").append('<option>'+data.UserLevel[k].user_level+'</option>')

         $("#emailLevel").append('<option>'+data.UserLevel[k].user_level+'</option>')

      }
      



         //  else{
         //    console.log("elseeeeee");
         //    $("h5#headingOne").show();
         //  }
         //  $("#redirect_link").attr('href', url);
         //  $("#redirect_link").text(url);
         $(".qrclick").attr("href", "/qr/PreTreatmentOverview/"+data.Info_Troubleshoot.slug+"");
          $("#equip_img").attr('src',data.image);
          $("#rightpanelequipid").html(data.Info_Troubleshoot.equip_id);
          $('#equip_name').html(data.Info_Troubleshoot.des);
          $('#panel_type').html(data.type);
          $('#ccv_name').html(data.name);
          $('#equip_spec').html(data.Info_Troubleshoot.spec);
          $('#equip_acc').html(data.Info_Troubleshoot.acc);
          $('#ccv_shade').html(data.color);
          $('#panel_manf').html(data.color_hex);
          $("#qr_code").attr('src', data.Info_Troubleshoot.qr_image);
          $("#rightpanel").css('right', '0');
          $("body").after(' <div class="modal-backdrop fade show"></div>');
          $("#equip_analysis").attr('href', '/scada/'+slug+'/analysis/');
          $("#equip_maint").attr('href','/eq/maint/'+slug+'/');
         //  $("#chart_name").text("Graphical Representation of  Performance of "+ which_equip);
         //  $("#start_b").attr('onclick', 'start('+'"'+which_equip+'"'+')');
         //  $("#delete_ccv").attr('onclick', 'delete('+'"'+which_equip+'"'+')');
          $('#ccv-id').attr('value', data.id);
          $('#slug_name').attr('value', data.slug_name);
          
         //  refreshdata(which_equip);
         
       }

       
    });


};





function myFunction() {
   // alert("hiiiii")
   var des = $("#tag_des").text()
   var up_vale = document.getElementById("values_pt").value
   console.log("value>>>>>>",des);
   console.log("updated value>>>>>>",up_vale);
   
   var csrftoken = $( "[name*='csrfmiddlewaretoken']" ).val();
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
      type: "POST",
      url: "/api/configuration/updatesp/",
      data: { 'des' : des,
              'up_vale' : up_vale },
      headers: {'X-CSRF-Token': csrftoken },         
      success: function (data) {

         

      }

   });

 }
var data = [] 
 function alertUpdate(){
   if($('#tag_type').text()=="bool"){
      console.log("jjjjjjjjjjjjjjjjjjjj");
      $("#min").hide()
      $("#max1").hide()
      $("#min").removeAttr('required')
      $("#text1").attr('required','false')
      $("#text2").attr('required','false')
      $("#text1").removeAttr('required')
      $("#text2").removeAttr('required')
      $("#max").attr('required','false')
      $("#enable").show() 
      
   }
   else if($('#tag_type').text()=="float"){
      $("#on").hide()
      $("#min").attr('required','true')
      $("#max").attr('required','true')
      $("#enable").show() 
      
   }
   
   
   $("#smslevel").attr('required','true')
   $("#emailLevel").attr('required','true')
   // if($("#min").val() != null){
   //    ("#enable").hide
   // }

    
    var des1 = selectedTd
    var min=document.getElementById("text1").value
    var max=document.getElementById("text2").value
    var sms_alert=document.querySelector('#sms').checked
    var sms_level=document.getElementById('smslevel').value
    var email_alert=document.querySelector('#email').checked
    var email_level=document.getElementById('emailLevel').value
    var push_alert=document.querySelector('#push_a').checked
    var fault=document.querySelector('#off').checked
    data={ 'tag_description':des1,
               'min_value':min,
               'max_value':max,
               'sms':sms_alert,
               'sms_level':sms_level,
               'email':email_alert,
               'email_level':email_level,
               'push':push_alert,
               'fault':fault},

    console.log("value>>>>>>",email_level);
    
    if($('#text1').val() == '' || $('#text2').val() == '' || document.querySelector('#off').checked==true ){
      //  return true
       
    }
    
    if (sms_alert != "" || email_alert != "" ||  push_alert != "" ){
      if (sms_alert != "" || email_alert != "" ){


        
         if(sms_alert != "" && email_alert != "" ){
            if(sms_level != "" && email_level!= ""){
               create_alert(data);
            }

         }
         
         else if(sms_alert != ""){
           
            if(sms_level != ""){
            
               create_alert(data);}
         }
         else if(email_alert != ""){
            
            if(email_level != ""){
               create_alert(data);
            }
            
            
         }
         
      }
      else{
        
            create_alert(data);
            
         }
         
      
      
   }
   else{
      
      alert(" PLEASE SELECT ALERT TYPE")
   }
       
      
   
   
 }
 function create_alert(data){
         var csrftoken = $( "[name*='csrfmiddlewaretoken']" ).val();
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
 

    console.log("hiii")
      $.ajax({
         type: "POST",
         url: "/alert/alert/",
         data: data,
         headers: {'X-CSRF-Token': csrftoken},
         success: function(data){
            location.reload()

         }
      });

 }
   

 function alertCheckbox(tag_description,data_type){
   if(data_type=="bool"){
      $("#min").hide()
      $("#max1").hide()
      $("#enable").show() 
      
   }
   else if(data_type=="float"){
      $("#on").hide()
      $("#enable").show() 
      
   }
        
       var des1 = tag_description
         
       var checkbox = document.querySelector('.alert1').checked
       console.log("des1::",des1)
       console.log("des1::",checkbox)
       var csrftoken = $( "[name*='csrfmiddlewaretoken']" ).val();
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
         type: "POST",
         url: "/alert/alert/",
         data: {'tag_description':des1,
                'checkbox':checkbox},
         headers: {'X-CSRF-Token': csrftoken},
         success: function(data){
           location.reload()

         }
      });
       
   
       
      
   
   
 }

 




$(".page-scroll").click(function() {
   $("svg.anim-left").addClass("sloides");
   $("#down").show(2000);
   $(this).hide();
});
$(".page-scrolls-down").click(function() {
   $("svg.anim-left").removeClass("sloides");
   $("#down").hide(500);
});


window.setInterval(function(){
var1 = Math.floor((Math.random() * 100) + 1);
var2 = 0;
var3 = Math.floor((Math.random() * 50) + 1);
var4 = Math.floor((Math.random() * 3) + 1.5);
var5 = Math.floor((Math.random() * 5) + 1.5);
var6 = Math.floor((Math.random() * 200) + 1.5);

results = [25,25,20,15,10,5];

total = 0;
for (i = 0;i <results.length; i++ ) {
    total += results[i];
    if (var1 < total) {
        var2 = i+5;
        break;
    }
    

}

$("#data_curr").html(+var1+ "&nbsp;" + "A")
$("#data_freq").html(+var2+ "&nbsp;" + "Hz")
$("#data_temp").html(+var3+ "&nbsp;" + "°C")
$("#data_vib").html(+var4+ "&nbsp;" + "")
$("#data_main").html(+var5+ "&nbsp;" + "")
$("#data_pump").html(+var6+ "&nbsp;" + "W")


// console.log(var1)
// console.log(var2)
}, 2000);







   $('.modalclose').click(function () {
      location.reload();
   
   })
   
   
   
   var zone = "none";
   var fac = [];
   var equip = [];
   var code = [];
   var des = [];
   // var spec = [];
   var model = [];
   // var table = $('#example').DataTable();
   
   
   function spec(which_zone) {
     var zone = "Zone" + which_zone;
      // location.reload();
   
   
   
     $.ajax({
   
        type: "GET",
         url: "/zonespecdata/",
         passive: true,
         data: {'zone': zone},
   
         async: true,
         success: function(data) {
           // console.log(data.data);
          var table_data = data;
          var table = $('#example').DataTable( {
            // "columnDefs": [{
            //     "visible": false,
            //     "targets": 2
            // }],
            "displayLength": 4,
            ordering: false,
   
   });
   for (var i = 0; i < data.length; i++) {
     // console.log(data[i].code);
     table.row.add([data[i].fac,data[i].equip,data[i].code,data[i].des,data[i].model," <input class='qty' type='text' name='' value=''> ", "<button type='button' class='btn btn-info active edit_btn' data-toggle='button' data-more='#sh' aria-pressed='true' style='font-size:6px;'><i class='ti-check text' aria-hidden='true'></i><i class='ti-plus text-active' aria-hidden='true'></i></button>" ]);
   
   // table.row.add(["Hello"]);
   
     table.draw();
   }
   $('#example').on('click', 'tbody .edit_btn', function () {
     var data_row = table.row($(this).closest('tr')).data();
     // var total = 0;
     // var tab = document.getElementById("example");
     // var r = tab.getElementsByTagName("tr");
     // console.log(r);
   
     // var trcount = table.row('tr');
     // for (var i = 0; i < r.length; i++) {
     //
     //   total++;
     //   console.log(total);
     // }
     // console.log(trcount);
     // var facility = data_row[0]
     // var equip = data_row[1]
     // var code = data_row[2]
     // var des = data_row[3]
     // var model = data_row[4]
     // var qty = $('.qty').val();
     // var data_dump = facility +","+ equip +","+ code +","+ des +","+ model
     // console.log(data_dump);
     // var checkedValue = ''
     // console.log(data_row[0],data_row[3]);
     $('.raise').click(function () {
   
         var facility = data_row[0]
         var equip = data_row[1]
         var code = data_row[2]
         var des = data_row[3]
         var model = data_row[4]
         var qty = $('.qty').val();
         var data_dump = facility + equip + code
         // console.log(data_dump);
   
   
   
   
   
         console.log("selected " + facility);
         console.log("selected " + equip);
         console.log("selected " + code);
         console.log("selected " + des);
         console.log("selected " + model);
         console.log("selected " + qty);
    //      for(var i=0; data_dump.length; i++){
    //            checkedValue = data_dump;
    // }
   
   
   
   
   
   
            $.ajax({
            url : "/spareraise/",
            type: "POST",
            data : {"facility": facility ,"equip": equip ,"code": code,"des": des,"model": model, },
          });
          })
   })
   }
   
   });
   
   }
var selectedTd=[]

   function alertFunction(tag_slug,data_type){
      $("#tag_type").text(data_type)
      
      console.log(tag_slug,data_type)
      if(data_type=="bool"){

         $("#min").hide()
         $("#max1").hide()
         $("#on").show()
         $("#enable").show() 

      }
      else if(data_type=="float"){
         $("#on").hide()
         $("#min").show()
         $("#max1").show()
         $("#enable").show() 
      }
         
         $('tr').each(function() {
            $(this).click(function() {
                selectedTd = $(this).children('td:first-child').text();
                $("#tag_data").text(selectedTd)
                console.log(selectedTd)
                
                
            });
            
        });
        $.ajax({
         type: "GET",
         url: "/alert/"+tag_slug+"/",
         
         success: function (data) {   
                console.log(data)
               $("#text1").val('')
               $("#text2").val('')
               $("#smslevel").val ('')
               $('#smslevel').hide()
               $("#sms").prop('checked',false)
               $("#emailLevel").val ('')
               $('#emailLevel').hide()
               $("#email").prop('checked',false)
               $("#push_a").prop('checked',false)

               if(data.length>0){
                 
                  $("#text1").val($("#text1").value=''+data[0].min_value+'')
                  $("#text2").val($("text2").value=''+data[0].max_value+'')
                  if (data[0].sms == true){
                     $("#sms").prop('checked',true)
                     $('#smslevel').show()
                     $("#smslevel").attr('required','true')
                     $("#smslevel").val (($("#smslevel")).value=''+data[0].sms_level+'')
                     
                  }
                  if (data[0].email == true){
                     $("#email").prop('checked',true)
                     $('#emailLevel').show()
                     $("#emailLevel").attr('required','true')
                     $("#emailLevel").val(($("#emailLevel")).value=''+data[0].email_level+'')
                                          
                  }
                  if (data[0].push == true){
                     $("#push_a").prop('checked',true)
                  
                  }
                  if (data[0].fault == true){
                     $("#off").prop('checked',true)
                  
                  }
             }
             
               
            
         }
   
      }); 
        
      $(".tag_desc1").dblclick(function() {
         console.log('double click');
         $("#enable").hide()
         
         

     });
     

   }
   $("#smslevel").hide()
   
   
   function change(){
      
      if($('#sms').is (':checked')){
         $("#smslevel").show()
         $("#smslevel").attr('required','true')
                 
      }
      else{
         $("#smslevel").hide()
         $("#smslevel").val ('')
      }
      
   }
   $("#emailLevel").hide()
   function change1(){
      
      if($('#email').is (':checked')){
         $("#emailLevel").show()
         $("#emailLevel").attr('required','true')
                 
      }
      else{
         $("#emailLevel").val ('')
         $("#emailLevel").hide()
         
      }
      
   }
 
   



    


   

   


   
  
  