var which_zone = {
  '1': zone_1,
  '2': zone_2,
};

$("#tspan3304").click(function(){
  $(".sidebar_menu").toggleClass("hide_menu");
  var selected_zone = which_zone[1];

  $("#tspan3304").toggleClass("zoneselect");
  $('#svg8').toggleClass('bottom_active');
  $('.main-footer').toggleClass('hide_footer');
});


function collect_zone_data(selected_zone){
  $ajax()

}


$("#tspan3304").click(function(){
  $(".sidebar_menu").toggleClass("hide_menu");
  var selected_zone = which_zone[2];

  $("#tspan3304").toggleClass("zoneselect");
  $('#svg8').toggleClass('bottom_active');
  $('.main-footer').toggleClass('hide_footer');
});
