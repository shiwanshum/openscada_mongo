$(function() {
  
  $('#myTable').DataTable( {
paging: true,

} );

});


// Actual AJAX Codes------------------------------------------------------------------------------------------------------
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
     avgtemp = parseFloat(data.avgtemp)
     avgfreq = data.avgfreq
     avgvib = data.avgvib
     avgcurr = data.avgcurr











     lineChart()

     // console.log(data.qs_data)
   },
   error: function (error_data) {
     console.log("error")
     console.log(error_data)

   }
})


function lineChart() {

var myChart = echarts.init(document.getElementById('main2'));

  // specify chart configuration item and data
  var option = {
  title : {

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
  },
  type: ['line', 'bar']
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

      tooltip: {
        trigger: 'axis',


        axisPointer: {
        type: 'cross',
        animation: true,
     label: {
     backgroundColor: '#505765'
   }}

      },
      legend: {
          data:['Temperature', 'Vibration', 'Frequency','Current'],
          x:'center',
          y:'30px',
      },
      dataZoom: [
        {
            show: true,
            realtime: true,
            start: 65,
            end: 85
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
        axisLine: {onZero: false},
        data: date
      },
      yAxis: [
{
type: 'value'
},
{
type: 'value'
},
{
type: 'value'
}
],

      series: [{
          name: 'Temperature',
          type: 'line',

          data: temperature
      },
      {
          name: 'Vibration',
          type: 'line',
          data: vibration
      },
      {
          name: 'Frequency',
          type: 'line',
          data: frequency
      },
      {
          name: 'Current',
          type: 'line',
          data: current
      }
    ]
  };

myChart.setOption(option);
  }
