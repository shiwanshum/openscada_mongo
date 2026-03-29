setInterval(function () {
	$.ajax({
		success: function (data) {
            console.log(data);
            data1 = data['bool_data1']
            data2 = data['bool_data2']
            data3 = data['bool_data3']
			data4 = data['word_data']

			for (var i = 0; i < data1.length; i++) {
				if (data1[i].status_type == 'RESET' && data1[i].value == true) {
					$('#' + data1[i].tag_id.toLowerCase()).removeClass('red')
                    $('#' + data1[i].tag_id.toLowerCase()).removeClass('orange')
                    $('#' + data1[i].tag_id.toLowerCase()).removeClass('yellow')
                    $('#' + data1[i].tag_id.toLowerCase()).css('fill', '#ccc')
                }
				else if (data1[i].status_type == 'EMERGENCY' && data1[i].value == true) {
					if (data1[i].value == true) {
                        $('#' + data1[i].tag_id.toLowerCase()).removeClass('reset')
                        $('#' + data1[i].tag_id.toLowerCase()).addClass('red')
						
					} else {
						$('#' + data1[i].tag_id.toLowerCase()).removeClass('red')
						
					}
				}
			 
				else if (data1[i].status_type == 'MANCALL' && data1[i].value == true) {

					if (data1[i].value == true) {
                        $('#' + data1[i].tag_id.toLowerCase()).removeClass('reset')
                        $('#' + data1[i].tag_id.toLowerCase()).addClass('orange')
					
					} else {
						$('#' + data1[i].tag_id.toLowerCase()).removeClass('orange')
					}
				}
				
				else if (data1[i].status_type == 'SUPCALL' && data1[i].value == true) {

					if (data1[i].value == true) {
                        $('#' + data1[i].tag_id.toLowerCase()).removeClass('reset')
                        $('#' + data1[i].tag_id.toLowerCase()).css('fill', 'orange')
					
					} else {
						$('#' + (data1[i].tag_id).toLowerCase()).css('fill', '#ccc')
					}
				} 

				else if (data1[i].status_type == 'TIMEOSUP' && data1[i].value == true) {

					if (data1[i].value == true) {
                        $('#' + data1[i].tag_id.toLowerCase()).removeClass('reset')
                        $('#' + data1[i].tag_id.toLowerCase()).css('fill', 'yellow')
					
					} else {
						$('#' + (data1[i].tag_id).toLowerCase()).css('fill', '#ccc')
					}
				} 

				else if (data1[i].status_type == 'PAUSUPCALL' && data1[i].value == true) {

					if (data1[i].value == true) {
						$('#' + data1[i].tag_id.toLowerCase()).removeClass('reset')
						$('#' + data1[i].tag_id.toLowerCase()).addClass('yellow')
					
					} else {
						$('#' + data1[i].tag_id.toLowerCase()).removeClass('yellow')
					}
				} 

				else if (data1[i].status_type == 'MISSCALL' && data1[i].value == true) {

					if (data1[i].value == true) {
						$('#' + data1[i].tag_id.toLowerCase()).removeClass('reset')
						$('#' + data1[i].tag_id.toLowerCase()).css('fill', 'white')
					
					} else {
						$('#' + (data1[i].tag_id).toLowerCase()).css('fill', '#ccc')
					}
                }
            }

            for (var j = 0; j < data2.length; j++) {
				if (data2[j].status_type == 'RESET' && data2[j].value == true) {
					$('#' + data2[j].tag_id.toLowerCase()).removeClass('red')
                    $('#' + data2[j].tag_id.toLowerCase()).removeClass('orange')
                    $('#' + data2[j].tag_id.toLowerCase()).removeClass('yellow')
                    $('#' + data2[j].tag_id.toLowerCase()).css('fill', '#ccc')
                }
				else if (data2[j].status_type == 'EMERGENCY' && data2[j].value == true) {
					if (data2[j].value == true) {
                        $('#' + data2[j].tag_id.toLowerCase()).removeClass('reset')
                        $('#' + data2[j].tag_id.toLowerCase()).addClass('red')
						
					} else {
						$('#' + data2[j].tag_id.toLowerCase()).removeClass('red')
						
					}
				}
			 
				else if (data2[j].status_type == 'MANCALL' && data2[j].value == true) {

					if (data2[j].value == true) {
                        $('#' + data2[j].tag_id.toLowerCase()).removeClass('reset')
                        $('#' + data2[j].tag_id.toLowerCase()).addClass('orange')
					
					} else {
						$('#' + data2[j].tag_id.toLowerCase()).removeClass('orange')
					}
				}
				
				else if (data2[j].status_type == 'SUPCALL' && data2[j].value == true) {

					if (data2[j].value == true) {
                        $('#' + data2[j].tag_id.toLowerCase()).removeClass('reset')
                        $('#' + data2[j].tag_id.toLowerCase()).css('fill', 'orange')
					
					} else {
						$('#' + (data2[j].tag_id).toLowerCase()).css('fill', '#ccc')
					}
				} 

				else if (data2[j].status_type == 'TIMEOSUP' && data2[j].value == true) {

					if (data2[j].value == true) {
                        $('#' + data2[j].tag_id.toLowerCase()).removeClass('reset')
                        $('#' + data2[j].tag_id.toLowerCase()).css('fill', 'yellow')
					
					} else {
						$('#' + (data2[j].tag_id).toLowerCase()).css('fill', '#ccc')
					}
				} 

				else if (data2[j].status_type == 'PAUSUPCALL' && data2[j].value == true) {

					if (data2[j].value == true) {
						$('#' + data2[j].tag_id.toLowerCase()).removeClass('reset')
						$('#' + data2[j].tag_id.toLowerCase()).addClass('yellow')
					
					} else {
						$('#' + data2[j].tag_id.toLowerCase()).removeClass('yellow')
					}
				} 

				else if (data2[j].status_type == 'MISSCALL' && data2[j].value == true) {

					if (data2[j].value == true) {
						$('#' + data2[j].tag_id.toLowerCase()).removeClass('reset')
						$('#' + data2[j].tag_id.toLowerCase()).css('fill', 'white')
					
					} else {
						$('#' + (data2[j].tag_id).toLowerCase()).css('fill', '#ccc')
					}
                }
            }


            for (var k = 0; k < data3.length; k++) {
				if (data3[k].status_type == 'RESET' && data3[k].value == true) {
					$('#' + data3[k].tag_id.toLowerCase()).removeClass('red')
                    $('#' + data3[k].tag_id.toLowerCase()).removeClass('orange')
                    $('#' + data3[k].tag_id.toLowerCase()).removeClass('yellow')
                    $('#' + data3[k].tag_id.toLowerCase()).css('fill', '#ccc')
                }
				else if (data3[k].status_type == 'EMERGENCY' && data3[k].value == true) {
					if (data3[k].value == true) {
						
						$('#' + data3[k].tag_id.toLowerCase()).addClass('red')
						
					} else {
						$('#' + data3[k].tag_id.toLowerCase()).removeClass('red')
						
					}
				}
			 
				else if (data3[k].status_type == 'MANCALL' && data3[k].value == true) {

					if (data3[k].value == true) {
						
						$('#' + data3[k].tag_id.toLowerCase()).addClass('orange')
					
					} else {
						$('#' + data3[k].tag_id.toLowerCase()).removeClass('orange')
					}
				}
				
				else if (data3[k].status_type == 'SUPCALL' && data3[k].value == true) {

					if (data3[k].value == true) {
						
						$('#' + data3[k].tag_id.toLowerCase()).css('fill', 'orange')
					
					} else {
						$('#' + (data3[k].tag_id).toLowerCase()).css('fill', '#ccc')
					}
				} 

				else if (data3[k].status_type == 'TIMEOSUP' && data3[k].value == true) {

					if (data3[k].value == true) {
						
						$('#' + data3[k].tag_id.toLowerCase()).css('fill', 'yellow')
					
					} else {
						$('#' + (data3[k].tag_id).toLowerCase()).css('fill', '#ccc')
					}
				} 

				else if (data3[k].status_type == 'PAUSUPCALL' && data3[k].value == true) {

					if (data3[k].value == true) {
						
						$('#' + data3[k].tag_id.toLowerCase()).addClass('yellow')
					
					} else {
						$('#' + data3[k].tag_id.toLowerCase()).removeClass('yellow')
					}
				} 

				else if (data3[k].status_type == 'MISSCALL' && data3[k].value == true) {

					if (data3[k].value == true) {
						
						$('#' + data3[k].tag_id.toLowerCase()).css('fill', 'white')
					
					} else {
						$('#' + (data3[k].tag_id).toLowerCase()).css('fill', '#ccc')
					}
                } 
            }
            


			if (data4 == undefined){
				console.log("No bool data")
				
			}
			else{
				for(var j= 0; j<data4.length; j++){
					$('#' + data4[j].tag_id.toLowerCase()).html(data4[j].value)
						
					}
				}

		},
		error: function (data) {
			
			console.log(data)
			if(data.status == 500){
				setTimeout("window.location=''",3000);
			}
		
			$(".toasts").html('<div class="jam">Oops! PLC ran into an eroor.</div>')
		},
		timeout: 3000,
    });
}, 2000);