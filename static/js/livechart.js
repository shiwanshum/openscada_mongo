function init_dashboard_chart() {
    if (typeof(echarts) === 'undefined') {
        return;
    }
    if ($('#dashboard_chart').length) {

        let dashboard_chart = echarts.init(document.getElementById('dashboard_chart'));
        dashboard_chart.showLoading();
        
        let data = [];
        let now = +new Date(2018, 9, 3);
        let oneDay = 24 * 3600 * 1000;
        let value = Math.random() * 1000;
        for (let i = 0; i < 1000; i++) {
            data.push(randomData());
        }

        function randomData() {
            now = new Date(+now + oneDay);
            value = value + Math.random() * 21 - 10;
            return {
                name: now.toString(),
                value: [
                    [now.getFullYear(), now.getMonth() + 1, now.getDate()].join('/'),
                    Math.round(value)
                ]
            }
        }
        option = {
            tooltip: {
                trigger: 'axis',
                formatter: function (params) {
                    params = params[0];
                    let date = new Date(params.name);
                    return date.getDate() + '/' + (date.getMonth() + 1) + '/' + date.getFullYear() + ' : ' + params.value[1];
                },
                axisPointer: {
                    animation: false
                }
            },
            xAxis: {
                type: 'time',
                splitLine: {
                    show: false
                }
            },
            yAxis: {
                type: 'value',
                boundaryGap: [0, '100%'],
                splitLine: {
                    show: false
                }
            },
            series: [{
                name: 'Data1',
                type: 'line',
                showSymbol: true,
                hoverAnimation: true,
                data: data
            }]
        };
        
        setInterval(function () {
        
            for (let i = 0; i < 5; i++) {
                data.shift();
                data.push(randomData());
            }
        
            dashboard_chart.setOption({
                series: [{
                    data: data
                }]
            });
        }, 1000);
        dashboard_chart.setOption(option);
        dashboard_chart.hideLoading();
    }
}

$(document).ready(function() {
    init_dashboard_chart();
});
