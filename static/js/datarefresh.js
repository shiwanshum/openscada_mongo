function auto_load(){
     $.ajax({
         url: "/index/",
         // passive: true,
         success: function(data){
           console.log(data.kwh);
             $("#kwh").html(data.kwh);
             $("#color").html(data.color);
             $("#jig_pro").html(data.jig_pro);
             $("#jig_pass").html(data.jig_pass);
             $("#water").html(data.water);
             $("#gas").html(data.gas);





             // //
             // $("#data_change").html(data);
             // // console.log(data);
             // $('#plc_color').html(data);

         }
     });
}

$(document).ready(function(){
   auto_load();
});

setInterval(auto_load,500);
