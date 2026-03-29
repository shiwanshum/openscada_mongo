var hulla = new hullabaloo();
function auto_load(){
     $.ajax({
        type: "GET",
         url: "/FAS-211/",
         // passive: true,
         dataType: "json",
         async: true,
         success: function(json){
             // $("#data_pump").html('');
             //

             $("#data_pump").html(json);
             // console.log(data);
             $("#data_voltage").html(json);

             $("#data_temp").html(json);
              $("#data_freq").html(json);
              $("#data_vib").html(json);
              $("#data_main").html(json);
              $("#data_curr").html(json);



                 if (json == 10) {
                    $("#fas211").attr('src' , "/static/mimics/fan/fant1red.png" );
                    $("#vibration").show();
                     // hulla.send("FAS-211 Fan encountered an Vibration Abnormal Condition, please look into error and dismiss the popup", "danger");
                  }  else if (json == 11){
                    $("#fas211").attr('src' , "/static/mimics/fan/fant1red.png" );
                    $("#vibration").show();
                  }  else if (json == 12){
                    $("#fas211").attr('src' , "/static/mimics/fan/fant1red.png" );
                    $("#overload").show();
                  }  else if (json == 38){
                    $("#fas211").attr('src' , "/static/mimics/fan/fant1red.png" );
                    $("#overload").show();
                  }  else if (json == 39){
                    $("#fas211").attr('src' , "/static/mimics/fan/fant1red.png" );
                    $("#overload").show();
                  }  else if (json == 40){
                    $("#fas211").attr('src' , "/static/mimics/fan/fant1red.png" );
                    $("#overload").show();
                  }

                    else{
                      $("#fas211").attr('src' , "/static/mimics/fan/fant1green.png" );
                    // $("#overload").hide();
                    }























         }
     });
}














$(document).ready(function(){
   auto_load();
});

setInterval(auto_load,500);

$("#start_fan").click(function(){
$("#fas211").attr('src', "/static/mimics/fan/fant1green.png");
  hulla.send("Fan is Starting Up", "success");
})


$("#stop_fan").click(function(){
         $("#fas211").attr('src', "/static/mimics/fan/fant1red.png");
         hulla.send("Fan Stopped", "danger");
})
