
date1 = []
ret_temp = []
ins_temp = []
supp = []


function getdetails(slug) {
   //  alert("checkkkkk")
   //  var equip = which_equip;
   //  var type = '';
    $.ajax({
       type: "GET",
       url: "/api/scada/PreTreatmentOverview/"+slug+"/",
       success: function (data) {
          $( "#oven" ).empty();
          console.log(data);
          
         // alert(data)

          if(data.type != "FAN"){
             $("#controls").show();
          }
          else{
             $("#controls").hide();
          }
         //  $("#redirect_link").attr('href', url);
         //  $("#redirect_link").text(url);
         $(".qrclick").attr("href", "/qr/PreTreatmentOverview/"+data.Info_Troubleshoot.slug+"");
          $("#equip_img").attr('src',data.image);
          $("#rightpanelequipid").html(data.Info_Troubleshoot.equip_id);
          $("#rightpanel").modal();
          $('#equip_name').html(data.Info_Troubleshoot.des);
          $('#panel_type').html(data.type);
          $('#ccv_name').html(data.name);
          $('#equip_spec').html(data.Info_Troubleshoot.spec);
          $('#equip_acc').html(data.Info_Troubleshoot.acc);
          $('#ccv_shade').html(data.color);
          $('#panel_manf').html(data.color_hex);
          $("#qr_code").attr('src', data.Info_Troubleshoot.qr_image);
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


console.log(var1)
console.log(var2)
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
   
   
   
   
  