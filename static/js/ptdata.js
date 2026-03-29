

   var temperature = [8];
   var vibration = [];
   var date = [];
   var frequency = [];
   var current = [];
   var avgtemp
   var avgfreq
   var avgvib
   var avgcurr
   var data1

   function auto_load(){
   $.ajax({
      // method: "GET",
      url: '/PTOverview/',
      success: function(data) {
        temperature = data.insert_opc
        // console.log(temperature);
        lineChart()
        update()
        barchart()

        // console.log(data.qs_data)
      },
      error: function (error_data) {
        console.log("error")
        console.log(error_data)

      }
   })








function lineChart() {



// $(document).ready(function () {
//
//     'use strict';

    // Main Template Color
    var brandPrimary = '#33b35a';


    // ------------------------------------------------------- //
    // Line Chart
    // ------------------------------------------------------ //
    var LINECHART = $('#testchart');
    var myLineChart = new Chart(LINECHART, {
        type: 'line',
        options: {
            legend: {
                display: true
            }
        },
        data: {
            labels: ["Red", 'Blue', "Green","rwygr","rwgrg","rwegr","rwgerrg"],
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

            ]
        }
    });







  }
// }

function barchart() {



// $(document).ready(function () {
//
//     'use strict';

    // Main Template Color
    var brandPrimary = '#33b35a';


    // ------------------------------------------------------- //
    // Line Chart
    // ------------------------------------------------------ //
    var LINECHART = $('#barchart');
    var mybarChart = new Chart(LINECHART, {
        type: 'bar',
        options: {
            legend: {
                display: true
            }
        },
        data: {
            labels: ["Red", 'Blue', "Green"],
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
                  data: ["15","25","50"],
                  spanGaps: false
              },

            ]
        }
    });


  }
}






$(document).ready(function(){
   auto_load();
  linechart();

});

setInterval(auto_load,500);
