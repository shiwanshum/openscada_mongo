var priority = "none";

function check(which_zone) {
  var priority = "priority" + which_zone;

  $.ajax({

     type: "POST",
      url: "/useralarmlog/",
      passive: true,
      data: {'priority': priority},
      

    })
}
