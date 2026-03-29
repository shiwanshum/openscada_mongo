$(document).ready(function(){
  // $("#PUS_111_G").click(function(){
  //   $(".sidebar_menu").toggleClass("hide_menu");
  //   $("#path6458").toggleClass("border");
  //     $("#primerfan1").toggleClass("border");
  //   $('#svg8').toggleClass('bottom_active');
  //   $('.main-footer').toggleClass('hide_footer');
  //
  // });
  // $("#tspan3304").click(function(){
  //   $(".sidebar_menu").toggleClass("hide_menu");
  //
  //     $("#spareparts").show();
  //   $('#svg8').toggleClass('bottom_active');
  //   $('.main-footer').toggleClass('hide_footer');
  // });

});

toastr.options = {
  "closeButton": true,
  "debug": false,
  "newestOnTop": true,
  "progressBar": true,
  "positionClass": "toast-bottom-right",
  "preventDuplicates": true,
  "onclick": null,
  "showDuration": "100",
  "hideDuration": "100",
  "timeOut": "5000",
  "extendedTimeOut": "1000",
  "showEasing": "swing",
  "hideEasing": "linear",
  "showMethod": "fadeIn",
  "hideMethod": "fadeOut"
}
var pus_111_state
var check

function auto_load(){
     $.ajax({
        type: "GET",
         url: "/PTOverview/",
         // passive: true,
         cache: false,
         dataType: "json",
         async: true,
         success: function(data){

         pus_111_state = data.pus_111
         // $("#tspan6618").html(pus_111_state);
         valuedisplay()
         statechange()









         }
     });
}
function statechange() {
   if (pus_111_state == 55){
     document.getElementById('PUS_111_F').style.fill='#00ff00';
    toastr.success("PUS_111 Pump Started");
   }
   else{
     document.getElementById('PUS_111_F').style.fill='#ff0000';
     toastr.error("PUS_111", "Pump Tripped");

   }

}

function valuedisplay() {
  $("#tspan6618").html(pus_111_state);


}





$(document).ready(function(){
   auto_load();
});

setInterval(auto_load,900);
