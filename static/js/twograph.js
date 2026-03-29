let theme = {
        color: [
            '#26B99A', '#34495E', '#BDC3C7', '#3498DB',
            '#9B59B6', '#8abb6f', '#759c6a', '#bfd3b7'
        ],

        title: {
            itemGap: 8,
            textStyle: {
                fontWeight: 'normal',
                color: '#408829'
            }
        },

        dataRange: {
            color: ['#1f610a', '#97b58d']
        },

        toolbox: {
            color: ['#408829', '#408829', '#408829', '#408829']
        },

        tooltip: {
            backgroundColor: 'rgba(0,0,0,0.5)',
            axisPointer: {
                type: 'line',
                lineStyle: {
                    color: '#408829',
                    type: 'dashed'
                },
                crossStyle: {
                    color: '#408829'
                },
                shadowStyle: {
                    color: 'rgba(200,200,200,0.3)'
                }
            }
        },

        dataZoom: {
            dataBackgroundColor: '#eee',
            fillerColor: 'rgba(64,136,41,0.2)',
            handleColor: '#408829'
        },
        grid: {
            borderWidth: 0
        },

        categoryAxis: {
            axisLine: {
                lineStyle: {
                    color: '#408829'
                }
            },
            splitLine: {
                lineStyle: {
                    color: ['#eee']
                }
            }
        },

        valueAxis: {
            axisLine: {
                lineStyle: {
                    color: '#408829'
                }
            },
            splitArea: {
                show: true,
                areaStyle: {
                    color: ['rgba(250,250,250,0.1)', 'rgba(200,200,200,0.1)']
                }
            },
            splitLine: {
                lineStyle: {
                    color: ['#eee']
                }
            }
        },
        timeline: {
            lineStyle: {
                color: '#408829'
            },
            controlStyle: {
                normal: { color: '#408829' },
                emphasis: { color: '#408829' }
            }
        },

        k: {
            itemStyle: {
                normal: {
                    color: '#68a54a',
                    color0: '#a9cba2',
                    lineStyle: {
                        width: 1,
                        color: '#408829',
                        color0: '#86b379'
                    }
                }
            }
        },
        map: {
            itemStyle: {
                normal: {
                    areaStyle: {
                        color: '#ddd'
                    },
                    label: {
                        textStyle: {
                            color: '#c12e34'
                        }
                    }
                },
                emphasis: {
                    areaStyle: {
                        color: '#99d2dd'
                    },
                    label: {
                        textStyle: {
                            color: '#c12e34'
                        }
                    }
                }
            }
        },
        force: {
            itemStyle: {
                normal: {
                    linkStyle: {
                        strokeColor: '#408829'
                    }
                }
            }
        },
        chord: {
            padding: 4,
            itemStyle: {
                normal: {
                    lineStyle: {
                        width: 1,
                        color: 'rgba(128, 128, 128, 0.5)'
                    },
                    chordStyle: {
                        lineStyle: {
                            width: 1,
                            color: 'rgba(128, 128, 128, 0.5)'
                        }
                    }
                },
                emphasis: {
                    lineStyle: {
                        width: 1,
                        color: 'rgba(128, 128, 128, 0.5)'
                    },
                    chordStyle: {
                        lineStyle: {
                            width: 1,
                            color: 'rgba(128, 128, 128, 0.5)'
                        }
                    }
                }
            }
        },
        gauge: {
            startAngle: 225,
            endAngle: -45,
            axisLine: {
                show: true,
                lineStyle: {
                    color: [
                        [0.2, '#86b379'],
                        [0.8, '#68a54a'],
                        [1, '#408829']
                    ],
                    width: 8
                }
            },
            axisTick: {
                splitNumber: 10,
                length: 12,
                lineStyle: {
                    color: 'auto'
                }
            },
            axisLabel: {
                textStyle: {
                    color: 'auto'
                }
            },
            splitLine: {
                length: 18,
                lineStyle: {
                    color: 'auto'
                }
            },
            pointer: {
                length: '90%',
                color: 'auto'
            },
            title: {
                textStyle: {
                    color: '#333'
                }
            },
            detail: {
                textStyle: {
                    color: 'auto'
                }
            }
        },
        textStyle: {
            fontFamily: 'Arial, Verdana, sans-serif'
        }
    };

function init_dashboard_chart() {

    if (typeof(echarts) === 'undefined') {
        return;
    }
    if ($('#graph_chart').length) {
        const Data1_score = [0.0,
0.0,
0.0,
0.09,
0.0,
0.16,
0.21,
0.22,
0.22,
0.23,
0.22,
0.19,
0.17,
0.19,
0.22,
0.23,
0.22,
0.18,
0.19,
0.16,
0.2,
0.18,
0.21,
0.21,
0.16,
0.16,
0.17,
0.15,
0.11,
0.2,
0.28,
0.09,
0.12,
0.2,
0.23,
0.15,
0.17,
0.17,
0.24,
0.19,
0.23,
0.13,
0.15,
0.16,
0.12,
0.11,
0.09,
0.1,
0.12,
0.12,
0.12,
0.11,
0.07,
0.11,
0.08,
0.09,
0.08,
0.08,
0.11,
0.08,
0.08,
0.07,
0.06,
0.0,
0.0,
0.0,
0.0,
0.0,
0.0,
0.0,
0.0,
0.0];
        const participant_score = [0.0,
0.0,
0.0,
0.04,
0.0,
0.11,
0.01,
0.1,
1.07,
0.24,
0.45,
0.95,
0.25,
0.37,
0.06,
0.01,
0.11,
4.54,
26.72,
4.16,
19.64,
4.04,
4.77,
5.19,
2.66,
0.66,
0.67,
7.86,
1.16,
3.09,
0.7,
0.59,
0.66,
0.5,
0.6,
0.43,
0.32,
0.27,
0.82,
0.98,
1.06,
1.04,
1.11,
1.32,
0.52,
0.39,
0.23,
0.24,
0.84,
0.34,
0.35,
0.3,
0.28,
0.23,
0.23,
0.18,
0.15,
0.23,
0.26,
0.26,
0.13,
0.09,
0.09,
0.0,
0.0,
0.0,
0.0,
0.0,
0.0,
0.0,
0.0,
0.0];

        let graph_chart = echarts.init(document.getElementById('graph_chart'), theme);
        graph_chart.showLoading();
        months_xAxis = ['Jan/2013', 'Feb/2013', 'Mar/2013', 'Apr/2013', 'May/2013', 'Jun/2013', 'Jul/2013',
                         'Aug/2013', 'Sep/2013', 'Oct/2013', 'Nov/2013', 'Dec/2013', 'Jan/2014', 'Feb/2014', 'Mar/2014',
                         'Apr/2014', 'May/2014', 'Jun/2014', 'Jul/2014', 'Aug/2014', 'Sep/2014', 'Oct/2014', 'Nov/2014',
                         'Dec/2014', 'Jan/2015', 'Feb/2015', 'Mar/2015', 'Apr/2015', 'May/2015', 'Jun/2015', 'Jul/2015',
                         'Aug/2015', 'Sep/2015', 'Oct/2015', 'Nov/2015', 'Dec/2015', 'Jan/2016', 'Feb/2016', 'Mar/2016',
                         'Apr/2016', 'May/2016', 'Jun/2016', 'Jul/2016', 'Aug/2016', 'Sep/2016', 'Oct/2016', 'Nov/2016',
                         'Dec/2016', 'Jan/2017', 'Feb/2017', 'Mar/2017', 'Apr/2017', 'May/2017', 'Jun/2017', 'Jul/2017',
                         'Aug/2017', 'Sep/2017', 'Oct/2017', 'Nov/2017', 'Dec/2017', 'Jan/2018', 'Feb/2018', 'Mar/2018'
                         ];
        option = {
                grid: {
                    bottom: 80
                },
                tooltip : {
                    trigger: 'axis',
                    formatter: function(params){
                        return params[0].name + "<br>"+ params[0].marker + "Data1: "+params[0].value + "<br>" + params[1].marker + "Data2: " + params[1].value+"%"
                    },
                    axisPointer: {
                        type: 'cross',
                        animation: false,
                        label: {
                            backgroundColor: '#505765'
                        }
                    }
                },
                legend: {
                    data:['Data1','Data2'],
                    x: 'center',
                    y: '30px'
                },
                xAxis : [
                    {
                        type : 'category',
                        boundaryGap : false,
                        axisLine: {onZero: false},
                        data : months_xAxis
                    }
                ],
                yAxis: [
                    {
                        type: 'value'
                    },
                    {
                        type: 'value'
                    },
                ],
                series: [
                    {
                        name:'Data1',
                        type:'line',
                        smooth: true,
                        animation: true,
                        stack: 'Data1',
                        areaStyle: {
                            normal: {}
                        },
                        lineStyle: {
                            normal: {
                                width: 1
                            }
                        },
                        data: Data1_score
                    },
                    {
                        name:'Data2',
                        type:'line',
                        yAxisIndex:1,
                        smooth: true,
                        stack: 'Data2',
                        animation: true,
                        areaStyle: {
                            normal: {}
                        },
                        lineStyle: {
                            normal: {
                                width: 1
                            }
                        },
                        data: participant_score
                    }
                ],

            };
        dashboard_chart.setOption(option);
        dashboard_chart.hideLoading();
    }
}

$(document).ready(function() {
    init_dashboard_chart();
});
