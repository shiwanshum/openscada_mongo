//    $(document).ready( function () {
//      $('#myTable').DataTable( {
//    paging: true,
//
// } );
//
//    } );
// slug= slugname();

// console.log(slug);
   var data = [];
   var temperature = [];
   var vibration = [];
   var date = [];
   var frequency = [];
   var current = [];
   var avgtemp
   var avgfreq
   var avgvib
   var avgcurr
   var endpoint = 'charttest'
   $.ajax({
      method: "GET",
      url: '/api/'+slug+'/',
      success: function(result) {
        for ( var i=0 ; i<result.data.length; i++ ) {
              data.push( [result.data[i].equip_id, result.data[i].temperature, result.data[i].vibration, result.data[i].frequency, result.data[i].current, result.data[i].date]  );
              temperature.push( parseInt(result.data[i].temperature),);
              vibration.push( parseInt(result.data[i].vibration),);
              frequency.push( parseInt(result.data[i].frequency),);
              current.push( parseInt(result.data[i].current),);
              var d = new Date(result.data[i].date);
              var date1=d.getFullYear()+'-'+((d.getMonth()+1)<10?"0"+(d.getMonth()+1):(d.getMonth()+1))+'-'+(d.getDate()<10?"0"+d.getDate():d.getDate());
              var time1=(d.getHours()<10?"0"+d.getHours():d.getHours())+':'+(d.getMinutes()<10?"0"+d.getMinutes():d.getMinutes())+':'+(d.getSeconds()<10?"0"+d.getSeconds():d.getSeconds());
              var final_date = date1 +' '+time1;
              date.push( final_date, );
          }
          console.log(date);
          // console.log(current);
          // console.log(frequency);
          // console.log(vibration);

        avgtemp = result.avg_temprature;
        avgfreq = result.avg_frequency;
        avgvib = result.avg_vibration;
        avgcurr = result.avg_current;
        // console.log(temperature);
        // lineChart()
        lineChart3()
        lineChart2()
        $('#example23').DataTable( {
          data:           data,
          deferRender:    true,
          paging: true,
          // scrollY:        200,
          // scrollCollapse: true,
          // scroller:       true
        } );

        // console.log(data.qs_data)
      },
      error: function (error_data) {
        console.log("error")
        console.log(error_data)

      }
   })






// function setChart() {
//
//
//
//
//    var ctx = document.getElementById("myChart").getContext('2d');
//    var myChart = new Chart(ctx, {
//        type: 'line',
//        data: {
//            labels: labels,
//            datasets: [{
//                label: '# of Votes',
//                data: default_data,
//                backgroundColor: [
//                    'rgba(255, 99, 132, 0.2)',
//                    'rgba(54, 162, 235, 0.2)',
//                    'rgba(255, 206, 86, 0.2)',
//                    'rgba(75, 192, 192, 0.2)',
//                    'rgba(153, 102, 255, 0.2)',
//                    'rgba(255, 159, 64, 0.2)'
//                ],
//                borderColor: [
//                    'rgba(255,99,132,1)',
//                    'rgba(54, 162, 235, 1)',
//                    'rgba(255, 206, 86, 1)',
//                    'rgba(75, 192, 192, 1)',
//                    'rgba(153, 102, 255, 1)',
//                    'rgba(255, 159, 64, 1)'
//                ],
//                borderWidth: 1
//            }]
//        },
//        options: {
//            scales: {
//                yAxes: [{
//                    ticks: {
//                        beginAtZero:true
//                    }
//                }]
//            }
//        }
//    });
// }
//

//
// function lineChart() {
//
//
//
// // $(document).ready(function () {
// //
// //     'use strict';
//
//     // Main Template Color
//     var brandPrimary = '#33b35a';
//
//
//     // ------------------------------------------------------- //
//     // Line Chart
//     // ------------------------------------------------------ //
//     var LINECHART = $('#myChart');
//     var myLineChart = new Chart(LINECHART, {
//         type: 'line',
//         options: {
//             legend: {
//                 display: true
//             }
//         },
//         data: {
//             labels: date,
//             datasets: [
//               {
//                   label: "Temperature",
//                   fill: true,
//                   lineTension: 0.3,
//                   backgroundColor: "rgba(77, 193, 75, 0.4)",
//                   borderColor: brandPrimary,
//                   borderCapStyle: 'butt',
//                   borderDash: [],
//                   borderDashOffset: 0.0,
//                   borderJoinStyle: 'miter',
//                   borderWidth: 1,
//                   pointBorderColor: brandPrimary,
//                   pointBackgroundColor: "#fff",
//                   pointBorderWidth: 1,
//                   pointHoverRadius: 5,
//                   pointHoverBackgroundColor: brandPrimary,
//                   pointHoverBorderColor: "rgba(220,220,220,1)",
//                   pointHoverBorderWidth: 2,
//                   pointRadius: 1,
//                   pointHitRadius: 10,
//                   data: temperature,
//                   spanGaps: false
//               },
//               {
//                   label: "Vibration",
//                   fill: true,
//                   lineTension: 0.3,
//                   backgroundColor: "rgba(75,192,192,0.4)",
//                   borderColor: "rgba(75,192,192,1)",
//                   borderCapStyle: 'butt',
//                   borderDash: [],
//                   borderDashOffset: 0.0,
//                   borderJoinStyle: 'miter',
//                   borderWidth: 1,
//                   pointBorderColor: "rgba(75,192,192,1)",
//                   pointBackgroundColor: "#fff",
//                   pointBorderWidth: 1,
//                   pointHoverRadius: 5,
//                   pointHoverBackgroundColor: "rgba(75,192,192,1)",
//                   pointHoverBorderColor: "rgba(220,220,220,1)",
//                   pointHoverBorderWidth: 2,
//                   pointRadius: 1,
//                   pointHitRadius: 10,
//                   data: vibration,
//                   spanGaps: false
//               },
//               {
//                   label: "Current",
//                   fill: true,
//                   lineTension: 0.3,
//                   backgroundColor: "rgba(75,192,192,0.4)",
//                   borderColor: "rgba(75,192,192,1)",
//                   borderCapStyle: 'butt',
//                   borderDash: [],
//                   borderDashOffset: 0.0,
//                   borderJoinStyle: 'miter',
//                   borderWidth: 1,
//                   pointBorderColor: "rgba(75,192,192,1)",
//                   pointBackgroundColor: "#fff",
//                   pointBorderWidth: 1,
//                   pointHoverRadius: 5,
//                   pointHoverBackgroundColor: "rgba(75,192,192,1)",
//                   pointHoverBorderColor: "rgba(220,220,220,1)",
//                   pointHoverBorderWidth: 2,
//                   pointRadius: 1,
//                   pointHitRadius: 10,
//                   data: current,
//                   spanGaps: false
//               },
//               {
//                   label: "Frequency",
//                   fill: true,
//                   lineTension: 0.3,
//                   backgroundColor: "rgba(75,192,192,0.4)",
//                   borderColor: "rgba(75,192,192,1)",
//                   borderCapStyle: 'butt',
//                   borderDash: [],
//                   borderDashOffset: 0.0,
//                   borderJoinStyle: 'miter',
//                   borderWidth: 1,
//                   pointBorderColor: "rgba(75,192,192,1)",
//                   pointBackgroundColor: "#fff",
//                   pointBorderWidth: 1,
//                   pointHoverRadius: 5,
//                   pointHoverBackgroundColor: "rgba(75,192,192,1)",
//                   pointHoverBorderColor: "rgba(220,220,220,1)",
//                   pointHoverBorderWidth: 2,
//                   pointRadius: 1,
//                   pointHitRadius: 10,
//                   data: frequency,
//                   spanGaps: false
//               }
//             ]
//         }
//     });
//
//     // }
//   }

  function lineChart2() {
    var myChart = echarts.init(document.getElementById('myChart2'), 'infographic');

   // specify chart configuration item and data
   option = {
       tooltip: {
           trigger: 'axis'
       },

       toolbox: {
           show: true,
           feature: {

               magicType: { show: true, type: ['line', 'bar'] },
               restore: { show: true },
               saveAsImage: { show: true }
           }
       },
       // color: ["#55ce63", "#009efb"],
       calculable: true,
       xAxis: [{
           // type: 'category',
           data: ['Average Temperature', 'Average Vibrations', 'Average Frequency', 'Average Current']
       }],
       yAxis: [{
           type: 'value'
       }],
       series: [{
               // name: 'Site A',
               type: 'bar',
               barCategoryGap: '75%',
               data: [avgtemp, avgvib, avgfreq, avgcurr],
               markPoint: {
                 large:true,
                 data : [
                 {name: 'Average Temperature', value: Math.ceil(avgtemp), xAxis: "Average Temperature", yAxis: avgtemp},
                 {name: 'Average Vibrations', value: Math.ceil(avgvib), xAxis: "Average Vibrations", yAxis: avgvib},
                 {name: 'Average Frequency', value: Math.ceil(avgfreq), xAxis: "Average Frequency", yAxis: avgfreq},
                 {name: 'Average Current',  value: Math.ceil(avgvib), xAxis: "Average Current", yAxis: avgcurr},
               ]
             },
           }

       ]
   };
   if (option && typeof option === "object") {
    myChart.setOption(option, true), $(function() {
        function resize() {
            setTimeout(function() {
                myChart.resize()
            }, 100)
        }
        $(window).on("resize", resize), $(".sidebartoggler").on("click", resize)
    });
};
 // var brandPrimary = '#33b35a';
 //
 //  // $(document).ready(function () {
 //  //
 //  //     'use strict';
 //
 //      // Main Template Color
 //      var PIECHART = $('#myChart2');
 //      var myPieChart = new Chart(PIECHART, {
 //          type: 'bar',
 //
 //          data: {
 //              labels: [
 //                  "Average Temperature",
 //                  "Average Vibration",
 //                  "Average Frequency",
 //                  "Average Current",
 //              ],
 //              datasets: [
 //                  {
 //                      data: [avgtemp, avgvib, avgfreq, avgcurr],
 //                      borderWidth: [1, 1, 1,1],
 //                      backgroundColor: [
 //                          brandPrimary,
 //                          "rgba(75,192,192,1)",
 //                          "#FFCE56"
 //                      ],
 //                      hoverBackgroundColor: [
 //                          brandPrimary,
 //                          "rgba(75,192,192,1)",
 //                          "#FFCE56"
 //                      ]
 //                  }]
 //          }
 //      });

      // }
    }

  function lineChart3() {


    var myChart = echarts.init(document.getElementById('main2'),'infographic');

      // specify chart configuration item and data
      date = date.map(function (str) {
    return str.replace('2018/', '');
});
      var option = {
      title : {
        text: "Relational Graph"
      },
      tooltip: {
        trigger: 'axis',


        axisPointer: {
        type: 'cross',
        animation: true,
     label: {
     backgroundColor: '#505765'}}
      },
      grid: {
      bottom: 80
      },
      toolbox: {
      show: true,
      feature: {
        dataZoom: {
                  yAxisIndex: 'Zoom'
                },
      magicType: {
      show: true,
      title: {

      line: 'Line',
      bar: 'Bar',
      pie: 'Polar',
      zoom: 'Zoom'
      },

      type: ['line', 'bar','pie']
      },
      restore: {
      show: true,
      title: "Restore"
      },
      saveAsImage: {
      show: true,
      title: "Save Image"
    }
            }
      },



          legend: {
              data:['Temperature', 'Vibration', 'Frequency','Current'],

          },
          dataZoom: [
            {
                show: true,
                realtime: true,
                start: 75,
                end: 100
            },
            {
                type: 'inside',
                realtime: true,
                start: 65,
                end: 85
            }
        ],
          xAxis: {
            type : 'category',
            boundaryGap : false,
            axisLine: {onZero: true},
            // boundaryGap: ['85%'],
            data: ['26-11-2019','10-11-2019','1-11-2019']
          },
          yAxis: [{
            type: 'value'
            }],

          series: [{
              name: 'Temperature',
              type: 'line',
              data: ['6','3','5']
          },
          {
              name: 'Vibration',
              type: 'line',
              data: ['7', '4','2']
          },
          {
              name: 'Frequency',
              type: 'line',
              data: ['8', '3','7']
          },
          {
              name: 'Current',
              type: 'line',
              data: ['9', '7','2']
          }
        ]
      };

      if (option && typeof option === "object") {
        myChart.setOption(option, true), $(function() {
            function resize() {
                setTimeout(function() {
                    myChart.resize()
                }, 100)
            }
            $(window).on("resize", resize), $(".sidebartoggler").on("click", resize)
        });
    };

  }
