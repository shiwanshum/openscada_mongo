$(document).ready(function(){
  $("#primerfan").click(function(){
    $(".sidebar_menu").toggle('fast');
    $(".sidebar_menu").toggleClass("hide_menu");
    $("#primerfan").toggleClass("border");
      $("#primerfan1").toggleClass("border");
    $('#svg8').toggleClass('bottom_active');
    $('.main-footer').toggleClass('hide_footer');

  });
  $("#primerfan1").click(function(){
      $(".sidebar_menu").toggle('fast');
    $(".sidebar_menu").toggleClass("hide_menu");
    $('#svg8').toggleClass('bottom_active');
    $("#primerfan1").toggleClass("border");
    $("#primerfan").toggleClass("border");
  });

});








// var hulla = new hullabaloo();
function auto_load(){
     $.ajax({
        type: "GET",
         url: "/Overview/",
         // passive: true,
         dataType: "json",
         async: true,
         success: function(json){
                 $("#tspan4264").html(json);


                 if (json == 1) {
                     document.getElementById('primerfan').style.fill='#00ff00';
                     document.getElementById('primerfan1').style.fill='#00ff00';
                     document.getElementById('feedpump').style.fill='#00ff00';
                  }


                 if (json == 2) {
                      document.getElementById('foz1fan').style.fill='#00ff00';
                      document.getElementById('foz1fan2').style.fill='#00ff00';

                   }

                   if (json == 3) {
                       document.getElementById('basecoatfan').style.fill='#00ff00';
                       document.getElementById('basecoatfan2').style.fill='#00ff00';

                    }

                 if (json == 4) {
                        document.getElementById('foz2fan').style.fill='#00ff00';
                        document.getElementById('foz2fan2').style.fill='#00ff00';

                     }

                  if (json == 5) {
                         document.getElementById('clearcoatfan').style.fill='#00ff00';
                         document.getElementById('clearcoatfan2').style.fill='#00ff00';

                      }
                     if (json == 6) {
                          document.getElementById('foz2fan').style.fill='#ff0000';
                          document.getElementById('foz2fan2').style.fill='#ff0000';

                       }
                    if (json == 7) {
                           document.getElementById('basecoatfan').style.fill='#ff0000';
                           document.getElementById('basecoatfan2').style.fill='#ff0000';

                        }

                     if (json == 8) {
                            document.getElementById('foz1fan').style.fill='#ff0000';
                            document.getElementById('foz1fan2').style.fill='#ff0000';

                         }

                       if (json == 9) {
                             document.getElementById('primerfan').style.fill='#ff0000';
                             document.getElementById('primerfan1').style.fill='#ff0000';
                          }
                   if (json == 10) {
                              document.getElementById('clearcoatfan').style.fill='#ff0000';
                              document.getElementById('clearcoatfan2').style.fill='#ff0000';

                           }
                       if (json == 11) {
                              document.getElementById('feedpump').style.fill='#00ff00';
                               }

                               if (json == 12) {
                                     document.getElementById('standbypump').style.fill='#00ff00';

                                  }
                                  if (json == 13) {
                                        document.getElementById('circpump1').style.fill='#00ff00';

                                     }
                                     if (json == 14) {
                                           document.getElementById('circpump2').style.fill='#00ff00';

                                        }

                                        if (json == 15) {
                                              document.getElementById('circpump3').style.fill='#00ff00';

                                           }
                                           if (json == 16) {
                                                 document.getElementById('circpump4').style.fill='#00ff00';

                                              }

                                              if (json == 17) {
                                                    document.getElementById('chemicalpump1').style.fill='#00ff00';

                                                 }
                                                 if (json == 18) {
                                                       document.getElementById('chemicalpump2').style.fill='#00ff00';

                                                    }
                                                    if (json == 19) {
                                                          document.getElementById('drainpump').style.fill='#00ff00';

                                                       }
                                                       if (json == 20) {
                                                             document.getElementById('drainpump').style.fill='#ff0000';

                                                          }
                                                          if (json == 21) {
                                                                document.getElementById('chemicalpump2').style.fill='#ff0000';

                                                             }
                                                             if (json == 22) {
                                                                   document.getElementById('chemicalpump1').style.fill='#ff0000';

                                                                }
                                                                if (json == 23) {
                                                                      document.getElementById('circpump3').style.fill='#ff0000';

                                                                   }
                                                                   if (json == 24) {
                                                                         document.getElementById('circpump4').style.fill='#ff0000';

                                                                      }
                                                                      if (json == 25) {
                                                                            document.getElementById('circpump2').style.fill='#ff0000';

                                                                         }
                                                                         if (json == 25) {
                                                                               document.getElementById('circpump1').style.fill='#ff0000';

                                                                            }
                                                                            if (json == 26) {
                                                                                  document.getElementById('feedpump').style.fill='#ff0000';

                                                                               }
                                                                               if (json == 26) {
                                                                                     document.getElementById('standbypump').style.fill='#ff0000';

                                                                                  }







































         }
     });
}

$(document).ready(function(){
   auto_load();
});

setInterval(auto_load,500);


// Highcharts.setOptions({
//   global: {
//     useUTC: false
//   }
// });

// Highcharts.chart('container', {
//   chart: {
//     type: 'spline',
//     animation: Highcharts.svg, // don't animate in old IE
//     marginRight: 10,
//     events: {
//       load: function () {

//         // set up the updating of the chart each second
//         var series = this.series[0];
//         setInterval(function () {
//           var x = (new Date()).getTime(), // current time
//             y = Math.random();
//           series.addPoint([x, y], true, true);
//         }, 1000);
//       }
//     }
//   },
//   title: {
//     text: 'PRIMER-COAT BOOTH EXHAUST FAN - FAE-110'
//   },
//   xAxis: {
//     type: 'datetime',
//     tickPixelInterval: 150
//   },
//   yAxis: {
//     title: {
//       text: 'Value'
//     },
//     plotLines: [{
//       value: 0,
//       width: 1,
//       color: '#808080'
//     }]
//   },
//   tooltip: {
//     formatter: function () {
//       return '<b>' + this.series.name + '</b><br/>' +
//         Highcharts.dateFormat('%Y-%m-%d %H:%M:%S', this.x) + '<br/>' +
//         Highcharts.numberFormat(this.y, 2);
//     }
//   },
//   legend: {
//     enabled: false
//   },
//   exporting: {
//     enabled: false
//   },
//   series: [{
//     name: 'Random data',
//     data: (function () {
//       // generate an array of random data
//       var data = [],
//         time = (new Date()).getTime(),
//         i;

//       for (i = -19; i <= 0; i += 1) {
//         data.push({
//           x: time + i * 1000,
//           y: Math.random()
//         });
//       }
//       return data;
//     }())
//   }]
// });
