
// var hulla = new hullabaloo();
function auto_load(){
     $.ajax({
        type: "GET",
         url: "/pretreatment/",
         // passive: true,
         dataType: "json",
         async: true,
         success: function(json){

            $("#pv1").html(json);
            $("#pv2").html(json);
            $("#pv3").html(json);
            $("#pv4").html(json);
            $("#pv5").html(json);
            $("#pv6").html(json);

                 if (json == 10) {
                    $("#wr1pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                    // $('#vibration').show();
                  }

                else if (json == 11) {
                  $("#wr1pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );


                }
                else if (json == 12) {
                  $("#wr1pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );


                }
                else if (json == 13) {
                  $("#wr1pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );


                }
                else if (json == 14) {
                  $("#wr1pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );


                }
                else if (json == 15) {
                  $("#wr1pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );


                }

                else if (json == 16) {
                  $("#wr2pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }

                else if (json == 17) {
                  $("#wr2pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }

                else if (json == 18) {
                  $("#wr2pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }

                else if (json == 19) {
                  $("#wr2pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }

                else if (json == 20) {
                  $("#wr2pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }

                else if (json == 21) {
                  $("#wr3pump").attr('src' , "/static/mimics/pump/pumpdownred.png" );

                }

                else if (json == 22) {
                  $("#wr3pump").attr('src' , "/static/mimics/pump/pumpdownred.png" );

                }

                else if (json == 23) {
                  $("#wr3pump").attr('src' , "/static/mimics/pump/pumpdownred.png" );

                }

                else if (json == 24) {
                  $("#wr3pump").attr('src' , "/static/mimics/pump/pumpdownred.png" );

                }

                else if (json == 25) {
                  $("#wr3pump").attr('src' , "/static/mimics/pump/pumpdownred.png" );

                }

                else if (json == 26) {
                  $("#wr4pump").attr('src' , "/static/mimics/pump/pumpdownred.png" );

                }

                else if (json == 27) {
                  $("#wr4pump").attr('src' , "/static/mimics/pump/pumpdownred.png" );

                }

                else if (json == 28) {
                  $("#wr4pump").attr('src' , "/static/mimics/pump/pumpdownred.png" );

                }

                else if (json == 29) {
                  $("#wr4pump").attr('src' , "/static/mimics/pump/pumpdownred.png" );

                }

                else if (json == 30) {
                  $("#wr4pump").attr('src' , "/static/mimics/pump/pumpdownred.png" );

                }

                else if (json == 31) {
                  $("#wr5pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }

                else if (json == 32) {
                  $("#wr5pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }

                else if (json == 33) {
                  $("#wr5pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }

                else if (json == 34) {
                  $("#wr5pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }

                else if (json == 35) {
                  $("#wr5pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }

                else if (json == 36) {
                  $("#wr6pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }

                else if (json == 37) {
                  $("#wr6pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }

                else if (json == 38) {
                  $("#wr6pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }

                else if (json == 39) {
                  $("#wr6pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }

                else if (json == 40) {
                  $("#wr6pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }





                else{
                  $("#wr1pump").attr('src' , "/static/mimics/pump/pumpdownred.png" );
                  $("#wr2pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );
                  $("#wr3pump").attr('src' , "/static/mimics/pump/pumpdownred.png" );
                  $("#wr4pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );
                  $("#wr5pump").attr('src' , "/static/mimics/pump/pumpdownred.png" );
                  $("#wr6pump").attr('src' , "/static/mimics/pump/pumpdowngreen.png" );

                }

         }
     });
}

$(document).ready(function(){
   auto_load();
});

setInterval(auto_load,500);




var images = new Array()
images[0] = "/static/mimics/spray/sprayoff.png";
images[1] = "/static/mimics/spray/spraylow.png";
images[2] = "/static/mimics/spray/sprayhigh.png";
setInterval(changeImage, 1000);
var x=0;

function changeImage()
{
  for (var x = 0; x < images.length; x++) {
    // images[x]

document.getElementById("spray1").src=images[x]
document.getElementById("spray2").src=images[x]
document.getElementById("spray4").src=images[x]
document.getElementById("spray6").src=images[x]
}
// x++;
}

$(document).ready(function(){
   changeImage();
});
