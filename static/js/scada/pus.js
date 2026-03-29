function start_pump () {
    $(".red").hide()
    $(".green").addClass("dubt")
    $(".green").show()
  }
  function stop_pump () {
    $(".green").hide()
    $(".red").show()
  }
  window.setInterval(function(){
// var1 = Math.floor((Math.random() * 20) + 1);
// var2 = 0;
// var3 = Math.floor((Math.random() * 50) + 1);
// var4 = Math.floor((Math.random() * 3) + 1.5);
// var5 = Math.floor((Math.random() * 600) + 1.5);
// var6 = Math.floor((Math.random() * 200) + 1.5);

// results = [25,25,20,15,10,5];

// total = 0;
// for (i = 0;i <results.length; i++ ) {
//   total += results[i];
//   if (var1 < total) {
//       var2 = i+5;
//       break;
//   }
  

// }
// $("#data_curr").html(+var1+ "&nbsp;" + "A")
// $("#data_freq").html(+var2+ "&nbsp;" + "Hz")
// $("#data_temp").html(+var3+ "&nbsp;" + "°C")
// $("#data_vib").html(+var4+ "&nbsp;" + "")
// $("#data_main").html(+var5+ "&nbsp;" + "V")
// $("#data_pump").html(+var6+ "&nbsp;" + "W")


// // console.log(var1)
// // console.log(var2)
// 
  var url = location.href.split('/')
  var slug=url[5]
  var capital_slug=url[5].toLocaleUpperCase()
  // console.log(slug, 'slug');
  $('#equipname').html(slug)
  $('#motortable tbody').empty()
  $.ajax({
    type: "GET",
    url: "/api/scada/PreTreatmentOverview/"+slug+"/",
    success: function (data) {
        console.log(data);
      
        for(var i=0; i<data.Monitor.length; i++){

          for(var x=0; x<data.tag_data.length; x++){
       
             if(data.Monitor[i].tag_address == data.tag_data[x].tag_data){
                if(data.Monitor[i].equip_name == capital_slug){

                $("#motortable tbody").append('<tr><td>'+data.Monitor[i].tag_description+'</td><td>'+data.tag_data[x].value+'</td></tr>')

                }
            
          }

          }
         
    
        
      
    }
    $("#motortable tbody").append('<tr><td>TOTAL BREAKDOWN HOURS</td><td>'+data.Info_Troubleshoot.total_breakdown_hours+'</td></tr>')
    $("#motortable tbody").append('<tr><td>TOTAL HEALTHY HOURS</td><td>'+data.Info_Troubleshoot.total_healthy_hours+'</td></tr>')
for(var i=0;i<data.bool_data.length;i++){
  //  console.log(data.bool_data[i].status_type, 'cdsc');
  
  if(data.bool_data[i].tag_id == capital_slug){
    if(data.bool_data[i].status_type == 'RUNNING'){
      $('.green').show()
      $('.red').hide()
    }
    else if(data.bool_data[i].status_type == 'RUNNING'){
      $('.green').hide()
      $('.red').show()
    }
  
  }
  }
    },
  // error:function () {
  //   alert('hii')
  // },
  });
}, 10000);
var url = location.href.split('/')
  var slug=url[5]
  var capital_slug=url[5].toLocaleUpperCase()
  // console.log(slug, 'slug');
  $('#equipname').html(slug)
  $('#motortable tbody').empty()
  $.ajax({
    type: "GET",
    url: "/api/scada/PreTreatmentOverview/"+slug+"/",
    success: function (data) {
        console.log(data);
      
        for(var i=0; i<data.Monitor.length; i++){

          for(var x=0; x<data.tag_data.length; x++){
       
             if(data.Monitor[i].tag_address == data.tag_data[x].tag_data){
                if(data.Monitor[i].equip_name == capital_slug){

                $("#motortable tbody").append('<tr><td>'+data.Monitor[i].tag_description+'</td><td>'+data.tag_data[x].value+'</td></tr>')
              
                }
          }

          }

         
        
      
    }
    $("#motortable tbody").append('<tr><td>TOTAL BREAKDOWN HOURS</td><td>'+data.Info_Troubleshoot.total_breakdown_hours+'</td></tr>')
    $("#motortable tbody").append('<tr><td>TOTAL HEALTHY HOURS</td><td>'+data.Info_Troubleshoot.total_healthy_hours+'</td></tr>')
for(var i=0;i<data.bool_data.length;i++){
  //  console.log(data.bool_data[i].status_type, 'cdsc');
  
  if(data.bool_data[i].tag_id == capital_slug){
    if(data.bool_data[i].status_type == 'RUNNING'){
      $('.green').show()
      $('.red').hide()
    }
    else if(data.bool_data[i].status_type == 'RUNNING'){
      $('.green').hide()
      $('.red').show()
    }
  
  }
  }
    },
  // error:function () {
  //   alert('hii')
  // },
  });
