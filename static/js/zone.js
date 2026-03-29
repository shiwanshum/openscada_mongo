var zone = "none";
var temperature = [];
var vibration = [];
var date = [];
var frequency = [];
var current = [];
var equipid = [];
var avgtemp
var avgfreq
var avgvib
var avgcurr

function check(which_zone) {
  var zone = "Zone" + which_zone;

  $.ajax({

     type: "POST",
      url: "/equip/",
      passive: true,
      data: {'zone': zone},

      async: true,
      success: function(data){
        temperature = data.temperature
        date = data.date
        vibration = data.vibration
        frequency = data.frequency
        current = data.current
        equipid = data.equipid
        avgtemp = parseFloat(data.avgtemp)
        avgfreq = data.avgfreq
        avgvib = data.avgvib
        avgcurr = data.avgcurr


        console.log(temperature);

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

              tooltip: {
                trigger: 'axis',


                axisPointer: {
                type: 'cross',
                animation: false,
             label: {
             backgroundColor: '#505765'}}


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

       });


}
