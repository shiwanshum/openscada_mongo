   $(document).ready( function () {
     $('#myTable').DataTable( {
   paging: true,

} );

   } );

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
      url: '/charttest/',
      success: function(data) {
        temperature = data.temperature
        date = data.date
        vibration = data.vibration
        frequency = data.frequency
        current = data.current
        avgtemp = parseInt(data.avgtemp)
        avgfreq = data.avgfreq
        avgvib = data.avgvib
        avgcurr = data.avgcurr









        lineChart()
        lineChart2()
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


function lineChart() {



// $(document).ready(function () {
//
//     'use strict';

    // Main Template Color
    var brandPrimary = '#33b35a';


    // ------------------------------------------------------- //
    // Line Chart
    // ------------------------------------------------------ //
    var LINECHART = $('#myChart');
    var myLineChart = new Chart(LINECHART, {
        type: 'line',
        options: {
            legend: {
                display: true
            }
        },
        data: {
            labels: date,
            datasets: [
              {
                  label: "Temperature",
                  fill: true,
                  lineTension: 0.3,
                  backgroundColor: "rgba(77, 193, 75, 0.4)",
                  borderColor: brandPrimary,
                  borderCapStyle: 'butt',
                  borderDash: [],
                  borderDashOffset: 0.0,
                  borderJoinStyle: 'miter',
                  borderWidth: 1,
                  pointBorderColor: brandPrimary,
                  pointBackgroundColor: "#fff",
                  pointBorderWidth: 1,
                  pointHoverRadius: 5,
                  pointHoverBackgroundColor: brandPrimary,
                  pointHoverBorderColor: "rgba(220,220,220,1)",
                  pointHoverBorderWidth: 2,
                  pointRadius: 1,
                  pointHitRadius: 10,
                  data: temperature,
                  spanGaps: false
              },
              {
                  label: "Vibration",
                  fill: true,
                  lineTension: 0.3,
                  backgroundColor: "rgba(75,192,192,0.4)",
                  borderColor: "rgba(75,192,192,1)",
                  borderCapStyle: 'butt',
                  borderDash: [],
                  borderDashOffset: 0.0,
                  borderJoinStyle: 'miter',
                  borderWidth: 1,
                  pointBorderColor: "rgba(75,192,192,1)",
                  pointBackgroundColor: "#fff",
                  pointBorderWidth: 1,
                  pointHoverRadius: 5,
                  pointHoverBackgroundColor: "rgba(75,192,192,1)",
                  pointHoverBorderColor: "rgba(220,220,220,1)",
                  pointHoverBorderWidth: 2,
                  pointRadius: 1,
                  pointHitRadius: 10,
                  data: vibration,
                  spanGaps: false
              },
              {
                  label: "Current",
                  fill: true,
                  lineTension: 0.3,
                  backgroundColor: "rgba(75,192,192,0.4)",
                  borderColor: "rgba(75,192,192,1)",
                  borderCapStyle: 'butt',
                  borderDash: [],
                  borderDashOffset: 0.0,
                  borderJoinStyle: 'miter',
                  borderWidth: 1,
                  pointBorderColor: "rgba(75,192,192,1)",
                  pointBackgroundColor: "#fff",
                  pointBorderWidth: 1,
                  pointHoverRadius: 5,
                  pointHoverBackgroundColor: "rgba(75,192,192,1)",
                  pointHoverBorderColor: "rgba(220,220,220,1)",
                  pointHoverBorderWidth: 2,
                  pointRadius: 1,
                  pointHitRadius: 10,
                  data: current,
                  spanGaps: false
              },
              {
                  label: "Frequency",
                  fill: true,
                  lineTension: 0.3,
                  backgroundColor: "rgba(75,192,192,0.4)",
                  borderColor: "rgba(75,192,192,1)",
                  borderCapStyle: 'butt',
                  borderDash: [],
                  borderDashOffset: 0.0,
                  borderJoinStyle: 'miter',
                  borderWidth: 1,
                  pointBorderColor: "rgba(75,192,192,1)",
                  pointBackgroundColor: "#fff",
                  pointBorderWidth: 1,
                  pointHoverRadius: 5,
                  pointHoverBackgroundColor: "rgba(75,192,192,1)",
                  pointHoverBorderColor: "rgba(220,220,220,1)",
                  pointHoverBorderWidth: 2,
                  pointRadius: 1,
                  pointHitRadius: 10,
                  data: frequency,
                  spanGaps: false
              }
            ]
        }
    });

    // }
  }

  function lineChart2() {

 var brandPrimary = '#33b35a';

  // $(document).ready(function () {
  //
  //     'use strict';

      // Main Template Color
      var PIECHART = $('#myChart2');
      var myPieChart = new Chart(PIECHART, {
          type: 'pie',
          
          data: {
              labels: [
                  "Average Temperature",
                  "Average Vibration",
                  "Average Frequency",
                  "Average Current",
              ],
              datasets: [
                  {
                      data: [avgtemp, avgvib, avgfreq, avgcurr],
                      borderWidth: [1, 1, 1,1],
                      backgroundColor: [
                          brandPrimary,
                          "rgba(75,192,192,1)",
                          "#FFCE56"
                      ],
                      hoverBackgroundColor: [
                          brandPrimary,
                          "rgba(75,192,192,1)",
                          "#FFCE56"
                      ]
                  }]
          }
      });

      // }
    }
