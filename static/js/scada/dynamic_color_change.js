setInterval(function () {
	$.ajax({
		success: function (data) {
			console.log(data)
			data1 = data['bool_data']
			data2 = data['float_data']
			data3 = data['word_data']
			
			for (var i = 0; i < data1.length; i++) {
				if (data1[i].status_type == 'FAULT') {
					if (data1[i].value == true) {
						
						$('#' + data1[i].tag_id.toLowerCase() + '_3').removeClass('gear_animation')
						$('#' + data1[i].tag_id.toLowerCase() + '_1').css('fill', 'red')
						$('#' + data1[i].tag_id.toLowerCase() + '_2').css('fill', 'red')
					
						$('#' + (data1[i].tag_id).toLowerCase()).css('fill', 'red')
					} else if(data1[i].value == false ) {
						// $('#' + (data1[i].tag_id).toLowerCase() + '_1').css('fill', '#ccc')
						// $('#' + (data1[i].tag_id).toLowerCase() + '_2').css('fill', '#ccc')
						
						// $('#' + (data1[i].tag_id).toLowerCase()).css('fill', '#ccc')
						// $('#' + data1[i].tag_id.toLowerCase() + '_3').removeClass('gear_animation')

					}
				}
				else if (data1[i].status_type == 'RUNNING') {

					if (data1[i].value == true) {
						$('#' + data1[i].tag_id.toLowerCase() + '_1').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_2').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_3').addClass('gear_animation')
						
						$('#' + (data1[i].tag_id).toLowerCase()).css('fill', 'limegreen')
						// $('#' + (data1[i].tag_id).toLowerCase() + '_water_spray').css('display', 'block')
						$('#' + (data1[i].tag_id).toLowerCase() + '_water1').addClass('water1')
						$('#' + (data1[i].tag_id).toLowerCase() + '_water2').addClass('water1')
						$('#' + (data1[i].tag_id).toLowerCase() + '_water3').addClass('water1')
						$('#' + (data1[i].tag_id).toLowerCase() + '_water4').addClass('water1')
					} else if(data1[i].value == false) {
						// $('#' + (data1[i].tag_id).toLowerCase() + '_1').css('fill', '#ccc')
						// $('#' + (data1[i].tag_id).toLowerCase() + '_2').css('fill', '#ccc')
					
						// $('#' + (data1[i].tag_id).toLowerCase()).css('fill', '#ccc')
						// $('#' + data1[i].tag_id.toLowerCase() + '_3').removeClass('gear_animation')

					}

				} 
				else if (data1[i].status_type == 'START') {
				
					if (data1[i].value == true) {
						$('#' + (data1[i].tag_data)).css('fill', 'limegreen')
						
						
					} else if(data1[i].value == false) {
						$('#' + (data1[i].tag_data)).css('fill', '#ccc')
					}

				} 

				else if (data1[i].status_type == 'HEATUP') {
				
					if (data1[i].value == true) {
						$('#' + data1[i].tag_data).html('HEATUP COMPLETE')
						
						
					} else if(data1[i].value == false) {
						$('#' + data1[i].tag_data).html('')
					}

				} 

				else if (data1[i].status_type == 'LOW') {

					if (data1[i].value == true) {
						// console.log(data1[i].tag_id,"low")
						$('#burner_1').css('display', 'inline')
						$('#burner_2').css('display', 'inline')
						$('#burner_3').css('display', 'inline')
						$('#' + data1[i].tag_id.toLowerCase() + '_o1').addClass('orange_low')
						$('#' + data1[i].tag_id.toLowerCase() + '_o2').addClass('orange_low')
						$('#' + data1[i].tag_id.toLowerCase() + '_y1').addClass('yellow_low')
						$('#' + data1[i].tag_id.toLowerCase() + '_y2').addClass('yellow_low')
						$('#' + data1[i].tag_id.toLowerCase() + '_tank').html('LOW').addClass('red_kar')
						$('#' + data1[i].tag_id.toLowerCase()).css('fill', 'orange')
					} else  {
						// $('#burner_1').css('display', 'none')
						// $('#burner_2').css('display', 'none')
						// $('#burner_3').css('display', 'none')
						// $('#' + data1[i].tag_id.toLowerCase() + '_o1').removeClass('orange')
						// $('#' + data1[i].tag_id.toLowerCase() + '_o2').removeClass('orange')
						// $('#' + data1[i].tag_id.toLowerCase() + '_y1').removeClass('yellow')
						// $('#' + data1[i].tag_id.toLowerCase() + '_y2').removeClass('yellow')

					}

				} 

				else if (data1[i].status_type == 'HIGH') {
					if (data1[i].value == true) {
						$('#burner_1').css('display', 'inline')
						$('#burner_2').css('display', 'inline')
						$('#burner_3').css('display', 'inline')
						$('#' + data1[i].tag_id.toLowerCase() + '_o1').addClass('orange')
						$('#' + data1[i].tag_id.toLowerCase() + '_o2').addClass('orange')
						$('#' + data1[i].tag_id.toLowerCase() + '_y1').addClass('yellow')
						$('#' + data1[i].tag_id.toLowerCase() + '_y2').addClass('yellow')
						$('#' + data1[i].tag_id.toLowerCase() + '_tank').html('HIGH').addClass('green_kar')
						$('#' + data1[i].tag_id.toLowerCase()).css('fill', 'red')
					} else {
						// $('#burner_1').css('display', 'none')
						// $('#burner_2').css('display', 'none')
						// $('#burner_3').css('display', 'none')
						// $('#' + data1[i].tag_id.toLowerCase() + '_o1').removeClass('orange')
						// $('#' + data1[i].tag_id.toLowerCase() + '_o2').removeClass('orange')
						// $('#' + data1[i].tag_id.toLowerCase() + '_y1').removeClass('yellow')
						// $('#' + data1[i].tag_id.toLowerCase() + '_y2').removeClass('yellow')

					}

				} 
				else if (data1[i].status_type == 'OPEN' ) {
					if (data1[i].value == true) {
						$('#' + data1[i].tag_data).css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_rev').html('REV RUN')
						$('#' + data1[i].tag_id.toLowerCase() + '_fwd').html('FWD RUN')
						$('#' + data1[i].tag_id.toLowerCase() + '_a').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_b').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_close').css('display', 'none')
						$('#' + data1[i].tag_id.toLowerCase() + '_open').css('display', 'block')
					
						$('#' + (data1[i].tag_id).toLowerCase()).css('fill', 'limegreen')
						$('#' + (data1[i].tag_id).toLowerCase() + '_1').css('fill', 'limegreen')
					} else if(data1[i].value == false) {
						$('#' + data1[i].tag_data).css('fill', '#ccc')
						$('#' + data1[i].tag_id.toLowerCase() + '_rev').html('')
						$('#' + data1[i].tag_id.toLowerCase() + '_fwd').html('')
						$('#' + (data1[i].tag_id).toLowerCase() + '_a').css('fill', '#ccc')
						$('#' + (data1[i].tag_id).toLowerCase() + '_b').css('fill', '#ccc')
						$('#' + data1[i].tag_id.toLowerCase() + '_open').css('display', 'none')
						$('#' + (data1[i].tag_id).toLowerCase()).css('fill', '#ccc')
						$('#' + (data1[i].tag_id).toLowerCase() + '_1').css('fill', '#ccc')

					}

				}
				
				else if (data1[i].status_type == 'CLOSE') {

					if (data1[i].value == true) {
						$('#' + data1[i].tag_id.toLowerCase() + '_close').css('display', 'block')
						$('#' + data1[i].tag_id.toLowerCase() + '_open').css('display', 'none')
						
					} else if(data1[i].value == false) {
						// $('#' + (data1[i].tag_id).toLowerCase()).css('fill', '#ccc')
						// $('#' + data1[i].tag_id.toLowerCase() + '_3').removeClass('gear_animation')

					}

				}

				else if (data1[i].status_type == 'LEAK' && data1[i].value == true) {

					if (data1[i].value == true) {
						$('#' + data1[i].tag_id.toLowerCase()).css('fill', 'red')
						
						
					} else if(data1[i].value == false) {
						$('#' + data1[i].tag_id.toLowerCase()).css('fill', '#ccc')

					}

				}
			


            }
            for(var j= 0; j<data2.length; j++){

				if (data2[j].status_type == 'VFD_HZ') {
					
					$('#' + data2[j].tag_id.toLowerCase()).html(data2[j].value)
				    $('#' + data2[j].tag_id.toLowerCase() + '_hz').html(data2[j].value)
				}
				else if (data2[j].status_type == 'VFD_I') {
					
				    $('#' + data2[j].tag_id.toLowerCase() + '_I').html(data2[j].value)
				}
				else if (data2[j].status_type == 'I') {
					if (data2[j].tag_id == 'EEE_ANS_111'){

						$('#' + data2[j].tag_data).html(data2[j].value)
						if(data2[j].value>2){
							$('#' + data2[j].tag_data).css('fill', 'limegreen')
						}
							
					}else{
						$('#' + data2[j].tag_id.toLowerCase() + '_I').html(data2[j].value)
					}
				}
				else if (data2[j].status_type == 'VFD_V') {
					
				    $('#' + data2[j].tag_id.toLowerCase() + '_V').html(data2[j].value)
				}
				else if (data2[j].status_type == 'V') {
					
				    $('#' + data2[j].tag_id.toLowerCase() + '_V').html(data2[j].value)
				}
				else if (data2[j].status_type == 'PV') {
					$('#' + data2[j].tag_id.toLowerCase()).html(data2[j].value)
				    $('#' + data2[j].tag_id.toLowerCase() + '_V').html(data2[j].value)
				}
				else if (data2[j].status_type == 'HC_PV') {
					$('#' + data2[j].tag_id.toLowerCase()).html(data2[j].value)
					$('#' + data2[j].tag_id.toLowerCase() + '_HC_PV').html(data2[j].value)
				}
				// else if (data2[j].status_type == 'HC_SP') {
				// 	$('#' + data2[j].tag_id.toLowerCase()).html(data2[j].value)
				// }
				else if (data2[j].status_type == 'TOTAL') {
					$('#' + data2[j].tag_id.toLowerCase() + '_total').html(data2[j].value)
				}
				else if (data2[j].status_type == 'DAILY') {
					$('#' + data2[j].tag_id.toLowerCase() + '_daily').html(data2[j].value)
				}
				else if (data2[j].status_type == 'MV') {
					if (data2[j].value == '0'){

						$('#' + (data2[j].tag_id).toLowerCase()+ '_1').css('fill', 'yellow')
						$('#' + (data2[j].tag_id).toLowerCase()+ '_2').css('fill', 'limegreen')
						$('#' + (data2[j].tag_id).toLowerCase()+ '_3').css('fill', 'limegreen')
					}
					else if (data2[j].value > '0' && data2[j].value < '100'){
						$('#' + data2[j].tag_id.toLowerCase() + '_mv').html(data2[j].value)
						$('#' + (data2[j].tag_id).toLowerCase()+ '_1').css('fill', 'limegreen')
						$('#' + (data2[j].tag_id).toLowerCase()+ '_2').css('fill', 'limegreen')
						$('#' + (data2[j].tag_id).toLowerCase()+ '_3').css('fill', 'limegreen')
					}
					else if (data2[j].value == '100'){
						$('#' + data2[j].tag_id.toLowerCase() + '_mv').html(data2[j].value)
						$('#' + (data2[j].tag_id).toLowerCase()+ '_1').css('fill', 'limegreen')
						$('#' + (data2[j].tag_id).toLowerCase()+ '_2').css('fill', 'limegreen')
						$('#' + (data2[j].tag_id).toLowerCase()+ '_3').css('fill', 'yellow')
					}
					// $('#' + data2[j].tag_id.toLowerCase()).html(data2[j].value)
				}
			}
			if(data3 != undefined){
			for(var k= 0; k<data3.length; k++){
				if (data3[k].status_type == 'BURNER') {
					
					if(data3[k].value == '0'){
						$('#' + data3[k].tag_id.toLowerCase()).html('NORMAL').css('fill', 'white')
					}
					else if(data3[k].value == '1'){
						console.log("rohit");
						$('#' + data3[k].tag_id.toLowerCase()).html('BURNER READY').css('fill', 'white')
					}
					else if(data3[k].value == '2'){
						$('#' + data3[k].tag_id.toLowerCase()).html('PREPURGE START').css('fill', 'white')
					}
					else if(data3[k].value == '3'){
						$('#' + data3[k].tag_id.toLowerCase()).html('PREPURGE COMPLETE').css('fill', 'white')
					}
					else if(data3[k].value == '4'){
						$('#' + data3[k].tag_id.toLowerCase()).html('BURNER BLOWER ON').css('fill', 'white')
					}
					else if(data3[k].value == '5'){
						$('#' + data3[k].tag_id.toLowerCase()).html('IGNITION ON').css('fill', 'white')
					}
					else if(data3[k].value == '6'){
						$('#' + data3[k].tag_id.toLowerCase()).html('FLAME DETECTED').css('fill', 'white')
					}
					else if(data3[k].value == '7'){
						$('#' + data3[k].tag_id.toLowerCase()).html('LOW FIRE').css('fill', 'white')
					}
					else if(data3[k].value == '8'){
						$('#' + data3[k].tag_id.toLowerCase()).html('cONTROL START').css('fill', 'white')
					}
					else if(data3[k].value == '9'){
						$('#' + data3[k].tag_id.toLowerCase()).html('HEAT UP COMPLETE').css('fill', 'white')
					}
					else if(data3[k].value == '10'){
						$('#' + data3[k].tag_id.toLowerCase()).html('BURNER ABNORMAL').css('fill', 'white')
					}
					else if(data3[k].value == '11'){
						$('#' + data3[k].tag_id.toLowerCase()).html('HIGH FIRE').css('fill', 'white')
					}
					else if(data3[k].value == '12'){
						$('#' + data3[k].tag_id.toLowerCase()).html('POST PURGE').css('fill', 'white')
					}
					else if(data3[k].value == '13'){
						$('#' + data3[k].tag_id.toLowerCase()).html('BURNER OFF CMD').css('fill', 'white')
					}

				}


                
			}
		}

		},
		error: function (data) {
			
			console.log(data, 'error')
			if(data.status == 500){
				//setTimeout("window.location=''",3000);
			}
		
			// $(".toasts").html('<div class="jam">Oops! Kepserver ran into an error.</div>')
		},
		timeout: 3000,
    });
}, 3000);
