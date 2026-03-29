// toastr.options = {
//     "closeButton": true,
//     "debug": false,
//     "newestOnTop": true,
//     "progressBar": true,
//     "positionClass": "toast-bottom-right",
//     "preventDuplicates": true,
//     "onclick": null,
//     "showDuration": "100",
//     "hideDuration": "100",
//     "timeOut": "5000",
//     "extendedTimeOut": "1000",
//     "showEasing": "swing",
//     "hideEasing": "linear",
//     "showMethod": "fadeIn",
//     "hideMethod": "fadeOut"
//   };
  
  
  seconds = 0
  
  function refreshdata(slug){
    seconds += 1
   
    // console.log(seconds);
       $.ajax({
           url: "/GT_Divison/"+slug+"/",
          success: function(json){
               // $("#data_pump").html('');
            //    console.log(json);
  
               $("#data_pump").html(json['data1'] +" KWH");
               // console.log(data);
               $("#data_voltage").html(json['data2']+ " V");
  
               $("#data_temp").html(json['data4'] + " °C");
                $("#data_freq").html(json['data3']+ " Hz");
                $("#data_vib").html(json['data2']+ " Hz");
                $("#data_main").html(json['data4']+ " Hz");
                $("#data_curr").html(json['data1']+ " A") ;
                // if (seconds == 10) {
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //   // toastr.success("PUS_111 Pump Started");
                //   $.toast({
                //    heading: '<h3>Overload Alarm!</h3>',
                //    text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;">Troubleshoot</button> <a class="btn btn-warning" href="/overflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //    position: 'top-right',
                //    loaderBg:'#00ff00',
                //    icon: 'error',
                //    hideAfter: 3000,
                //    // stack: 6
                //  });
                //  $.toast({
                //   heading: '<h3>Vibration Alarm!</h3>',
                //   text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;"> Troubleshoot</button> <a class="btn btn-warning" href="/vibflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //   position: 'top-right',
                //   loaderBg:'#00ff00',
                //   icon: 'error',
                //   hideAfter: 3000,
                //   // stack: 6
                // });
                //  }
                //     // hulla.send("FAS-211 Fan encountered an Vibration Abnormal Condition, please look into error and dismiss the popup", "danger");
                //    else if (seconds == 11){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Vibration Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;"> Troubleshoot</button> <a class="btn btn-warning" href="/vibflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
  
                //  }  else if (seconds == 12){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Overload Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;">Troubleshoot</button> <a class="btn btn-warning" href="/overflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }  else if (seconds == 38){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Overload Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;">Troubleshoot</button> <a class="btn btn-warning" href="/overflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }  else if (seconds == 39){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Overload Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;">Troubleshoot</button> <a class="btn btn-warning" href="/vibflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }  else if (seconds == 40){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Overload Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;">Troubleshoot</button> <a class="btn btn-warning" href="/overflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }
                //  else if (seconds == 41){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Overload Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;">Troubleshoot</button> <a class="btn btn-warning" href="/overflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }
                //  else if (seconds == 42){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Overload Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;">Troubleshoot</button> <a class="btn btn-warning" href="/overflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }
                //  else if (seconds == 43){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Overload Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;">Troubleshoot</button> <a class="btn btn-warning" href="/overflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }
                //  else if (seconds == 44){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Overload Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;">Troubleshoot</button> <a class="btn btn-warning" href="/overflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }
                //  else if (seconds == 44){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Overload Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;">Troubleshoot</button> <a class="btn btn-warning" href="/overflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }
                //  else if (seconds == 45){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Overload Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;">Troubleshoot</button> <a class="btn btn-warning" href="/overflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }
                //  else if (seconds == 46){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Overload Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;">Troubleshoot</button> <a class="btn btn-warning" href="/overflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }
                //  else if (seconds == 52){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Vibration Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;"> Troubleshoot</button> <a class="btn btn-warning" href="/vibflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }
                //  else if (seconds == 53){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Vibration Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;"> Troubleshoot</button> <a class="btn btn-warning" href="/vibflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }
                //  else if (seconds == 54){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Vibration Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;"> Troubleshoot</button> <a class="btn btn-warning" href="/vibflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }
                //  else if (seconds == 55){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Vibration Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;"> Troubleshoot</button> <a class="btn btn-warning" href="/vibflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }
                //  else if (seconds == 56){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Vibration Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;"> Troubleshoot</button> <a class="btn btn-warning" href="/vibflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }
                //  else if (seconds == 57){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Vibration Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;"> Troubleshoot</button> <a class="btn btn-warning" href="/vibflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }
                //  else if (seconds == 58){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Vibration Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;"> Troubleshoot</button> <a class="btn btn-warning" href="/vibflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //  }
                //  else if (seconds == 59){
                //    $("#put211").attr('src' , "/static/mimics/pump/pumpt1red.png" );
                //    $.toast({
                //     heading: '<h3>Vibration Alarm!</h3>',
                //     text: 'Fan encountered Overload Abnormal.<div class ="row"><button class="btn btn-success" data-toggle="modal" data-target=".bs-example-modal-lg" style="padding:7px;"> Troubleshoot</button> <a class="btn btn-warning" href="/vibflow/" style="padding:7px;border-bottom:none;margin:0 3px;">Click Here For Troubleshoot by Flow Chart</a></div>',
                //     position: 'top-right',
                //     loaderBg:'#00ff00',
                //     icon: 'error',
                //     hideAfter: 3000,
                //     // stack: 6
                //   });
                //    seconds = 0
                //  }
  
  
                //    else{
                //      $("#put211").attr('src' , "/static/mimics/pump/pumpt1green.png" );
                //    // $("#overload").hide();
                //    // $("#vibration").hide();
                //    }
  
           }
       });
  }
  
  
  
  
  
  setInterval(refreshdata,1000);
  
  
 
  