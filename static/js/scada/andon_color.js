setInterval(function () {
	$.ajax({
		success: function (data) {
            
			data1 = data['bool_data']
			data2 = data['word_data']

			for (var i = 0; i < data1.length; i++) {
				// console.log("bool_data", data1[i])
				if (data1[i].status_type == 'RESET' && data1[i].value == true) {
					$('#' + data1[i].tag_id.toLowerCase()).removeClass('red')
					$('#' + data1[i].tag_id.toLowerCase()).removeClass('orange')
					$('#' + data1[i].tag_id.toLowerCase()).css('fill', '#ccc')
					$('#' + data1[i].tag_id.toLowerCase() + '_L').css('fill', '#ccc')
					$('#' + data1[i].tag_id.toLowerCase() + '_R').css('fill', '#ccc')
					$('#' + data1[i].tag_id.toLowerCase() + '_L').removeClass('orange')
					$('#' + data1[i].tag_id.toLowerCase() + '_R').removeClass('orange')
					$('#' + data1[i].tag_id.toLowerCase() + '_L').removeClass('yellow')
					$('#' + data1[i].tag_id.toLowerCase() + '_R').removeClass('yellow')
					$('#' + data1[i].tag_id.toLowerCase() + '_L').addClass('reset')
					$('#' + data1[i].tag_id.toLowerCase() + '_R').addClass('reset')

					
				
				
				}
				else if (data1[i].status_type == 'EMERGENCY' && data1[i].value == true) {
					if (data1[i].value == true) {
						$('#' + data1[i].tag_id.toLowerCase() + '_L').removeClass('reset')
						$('#' + data1[i].tag_id.toLowerCase() + '_R').removeClass('reset')
						$('#' + data1[i].tag_id.toLowerCase() + '_R').addClass('red')
						$('#' + data1[i].tag_id.toLowerCase() + '_L').addClass('red')
						$('#' + data1[i].tag_id.toLowerCase()).addClass('red')
						
					} else {
						$('#' + data1[i].tag_id.toLowerCase() + '_L').removeClass('red')
						$('#' + data1[i].tag_id.toLowerCase() + '_R').removeClass('red')
						$('#' + (data1[i].tag_id).toLowerCase() + '_L').css('fill', '#ccc')
						$('#' + (data1[i].tag_id).toLowerCase() + '_R').css('fill', '#ccc')
						
					}
				}
			 
				else if (data1[i].status_type == 'MANCALL' && data1[i].value == true) {

					if (data1[i].value == true) {
						$('#' + data1[i].tag_id.toLowerCase() + '_L').removeClass('reset')
						$('#' + data1[i].tag_id.toLowerCase() + '_R').removeClass('reset')
						$('#' + data1[i].tag_id.toLowerCase() + '_L').addClass('orange')
						$('#' + data1[i].tag_id.toLowerCase() + '_R').addClass('orange')
						$('#' + data1[i].tag_id.toLowerCase()).addClass('orange')
					
					} else {
						$('#' + data1[i].tag_id.toLowerCase() + '_L').removeClass('orange')
						$('#' + data1[i].tag_id.toLowerCase() + '_R').removeClass('orange')
					}
				}
				
				else if (data1[i].status_type == 'SUPCALL' && data1[i].value == true) {

					if (data1[i].value == true) {
						$('#' + data1[i].tag_id.toLowerCase() + '_L').removeClass('reset')
						$('#' + data1[i].tag_id.toLowerCase() + '_R').removeClass('reset')
						$('#' + data1[i].tag_id.toLowerCase() + '_L').css('fill', 'orange')
						$('#' + data1[i].tag_id.toLowerCase() + '_R').css('fill', 'orange')
						$('#' + data1[i].tag_id.toLowerCase()).css('fill', 'orange')
					
					} else {
						$('#' + (data1[i].tag_id).toLowerCase() + '_L').css('fill', '#ccc')
						$('#' + (data1[i].tag_id).toLowerCase() + '_R').css('fill', '#ccc')
					}
				} 

				else if (data1[i].status_type == 'TIMEOSUP' && data1[i].value == true) {

					if (data1[i].value == true) {
						$('#' + data1[i].tag_id.toLowerCase() + '_L').removeClass('reset')
						$('#' + data1[i].tag_id.toLowerCase() + '_R').removeClass('reset')
						$('#' + data1[i].tag_id.toLowerCase() + '_L').css('fill', 'yellow')
						$('#' + data1[i].tag_id.toLowerCase() + '_R').css('fill', 'yellow')
						$('#' + data1[i].tag_id.toLowerCase()).css('fill', 'yellow')
					
					} else {
						$('#' + (data1[i].tag_id).toLowerCase() + '_L').css('fill', '#ccc')
						$('#' + (data1[i].tag_id).toLowerCase() + '_R').css('fill', '#ccc')
					}
				} 

				else if (data1[i].status_type == 'PAUSUPCALL' && data1[i].value == true) {

					if (data1[i].value == true) {
						$('#' + data1[i].tag_id.toLowerCase() + '_L').removeClass('reset')
						$('#' + data1[i].tag_id.toLowerCase() + '_R').removeClass('reset')
						// $('#' + data1[i].tag_id.toLowerCase() + '_R').removeClass('reset')
						$('#' + data1[i].tag_id.toLowerCase() + '_L').addClass('yellow')
						$('#' + data1[i].tag_id.toLowerCase() + '_R').addClass('yellow')
						$('#' + data1[i].tag_id.toLowerCase()).addClass('yellow')
					
					} else {
						$('#' + data1[i].tag_id.toLowerCase() + '_L').removeClass('yellow')
						$('#' + data1[i].tag_id.toLowerCase() + '_R').removeClass('yellow')
					}
				} 

				else if (data1[i].status_type == 'MISSCALL' && data1[i].value == true) {

					if (data1[i].value == true) {
						$('#' + data1[i].tag_id.toLowerCase() + '_L').removeClass('reset')
						$('#' + data1[i].tag_id.toLowerCase() + '_R').removeClass('reset')
						$('#' + data1[i].tag_id.toLowerCase() + '_L').removeClass('white')
						$('#' + data1[i].tag_id.toLowerCase() + '_L').css('fill', 'white')
						$('#' + data1[i].tag_id.toLowerCase() + '_R').css('fill', 'white')
						$('#' + data1[i].tag_id.toLowerCase()).css('fill', 'white')
					
					} else {
						$('#' + (data1[i].tag_id).toLowerCase() + '_L').css('fill', '#ccc')
						$('#' + (data1[i].tag_id).toLowerCase() + '_R').css('fill', '#ccc')
					}
				} 

				

				else if (data1[i].status_type == 'ABNORMAL' && data1[i].value == true) {

					if (data1[i].value == true) {
						
						$('#' + data1[i].tag_id.toLowerCase()).css('fill', 'white')
					
					} else {
						$('#' + (data1[i].tag_id).toLowerCase()).css('fill', '#ccc')
						// $('#' + (data1[i].tag_id).toLowerCase() + '_R').css('fill', '#ccc')
					}
				} 
				
				


			}

			if (data2 == undefined){
				console.log("No bool data")
				
			}
			else{
				for(var j= 0; j<data2.length; j++){
					$('#' + data2[j].tag_id.toLowerCase()).html(data2[j].value)
						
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
}, 3000);