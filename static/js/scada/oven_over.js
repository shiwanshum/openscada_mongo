function getdetails(slug) {
        //  alert("checkkkkk")
        //  var equip = which_equip;
        //  var type = '';
         $.ajax({
            type: "GET",
            url: "/api/scada/OvenOverview/"+slug+"/",
            success: function (data) {
               alert("hiiiii");
               // console.log(data);
               
               // $( "#oven" ).empty();
             
     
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
              //  $("#equip_analysis").attr('href', '/GT_Divison/'+which_equip+'/analysis/');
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
      });
      $(".page-scrolls-down").click(function() {
         $("svg.anim-left").removeClass("sloides");
         $("#down").hide(500);
      });


  
    