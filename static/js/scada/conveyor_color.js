setInterval(function () {
	$.ajax({
		success: function (data) {
			console.log(data)
			data1 = data['bool_data']
			data2 = data['float_data']
			data3 = data['word_data']

			for (var i = 0; i < data1.length; i++) {

				if (data1[i].status_type == 'RUNNING' && data1[i].value == '1') {
					if (data1[i].value == true) {
						$('#' + data1[i].tag_id.toLowerCase() + '_11_1').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_11_1').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_11_2').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_11_3').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_11_4').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_11_5').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_12_1').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_12_2').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_12_3').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_12_4').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_12_5').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_13_1').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_13_2').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_13_3').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_13_4').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_13_5').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_1').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_2').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_11_1').addClass('green')
						$('#' + data1[i].tag_id.toLowerCase() + '_11_2').addClass('green')
						$('#' + data1[i].tag_id.toLowerCase() + '_11_3').addClass('green')
						$('#' + data1[i].tag_id.toLowerCase() + '_11_4').addClass('green')
						$('#' + data1[i].tag_id.toLowerCase() + '_11_5').addClass('green')
						                  
                  
					} else {
						console.log('falsew conditoon_ddattttaaa', data1[i]);

					}
				}
				else if (data1[i].status_type == 'OPEN' && data1[i].value == true) {
					
						$('#' + data1[i].tag_id.toLowerCase() + '_1').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_2').css('display', 'block')
						$('#' + data1[i].tag_id.toLowerCase() + '_2').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_3').css('display', 'block')
						$('#' + data1[i].tag_id.toLowerCase() + '_3').css('fill', 'limegreen')
					
				}
				
			
			else if (data1[i].status_type == 'CLOSE' && data1[i].value == true) {
					$('#' + data1[i].tag_id.toLowerCase() + '_1').css('fill', 'orange')
					$('#' + data1[i].tag_id.toLowerCase() + '_2').css('display', 'none')
					$('#' + data1[i].tag_id.toLowerCase() + '_3').css('display', 'none')
				

			}

			else if (data1[i].status_type == 'FAULT' && data1[i].value == true) {
				
				if (data1[i].value == true) {
					$('#' + data1[i].tag_id.toLowerCase() + '_11_1').removeClass('green')
					$('#' + data1[i].tag_id.toLowerCase() + '_11_2').removeClass('green')
					$('#' + data1[i].tag_id.toLowerCase() + '_11_3').removeClass('green')
					$('#' + data1[i].tag_id.toLowerCase() + '_11_4').removeClass('green')
					$('#' + data1[i].tag_id.toLowerCase() + '_11_5').removeClass('green')
					// $('#' + data1[i].tag_id.toLowerCase() + '_1').css('fill', 'red')
					$('#' + data1[i].tag_id.toLowerCase() + '_11_1').css('fill', 'red')
					$('#' + data1[i].tag_id.toLowerCase() + '_11_2').css('fill', 'red')
					$('#' + data1[i].tag_id.toLowerCase() + '_11_3').css('fill', 'red')
					$('#' + data1[i].tag_id.toLowerCase() + '_11_4').css('fill', 'red')
					$('#' + data1[i].tag_id.toLowerCase() + '_11_5').css('fill', 'red')
					$('#' + data1[i].tag_id.toLowerCase() + '_12_1').css('fill', 'red')
					$('#' + data1[i].tag_id.toLowerCase() + '_12_2').css('fill', 'red')
					$('#' + data1[i].tag_id.toLowerCase() + '_12_3').css('fill', 'red')
					$('#' + data1[i].tag_id.toLowerCase() + '_12_4').css('fill', 'red')
					$('#' + data1[i].tag_id.toLowerCase() + '_12_5').css('fill', 'red')
					$('#' + data1[i].tag_id.toLowerCase() + '_13_1').css('fill', 'red')
					$('#' + data1[i].tag_id.toLowerCase() + '_13_2').css('fill', 'red')
					$('#' + data1[i].tag_id.toLowerCase() + '_13_3').css('fill', 'red')
					$('#' + data1[i].tag_id.toLowerCase() + '_13_4').css('fill', 'red')
					$('#' + data1[i].tag_id.toLowerCase() + '_13_5').css('fill', 'red')
					
				} else {
					console.log("elseee fault");

				}

			}

			else if (data1[i].status_type == 'STOP' && data1[i].value == true) {
				
				if (data1[i].value == true) {
					$('#' + data1[i].tag_id.toLowerCase() + '_11_1').removeClass('green')
					$('#' + data1[i].tag_id.toLowerCase() + '_11_2').removeClass('green')
					$('#' + data1[i].tag_id.toLowerCase() + '_11_3').removeClass('green')
					$('#' + data1[i].tag_id.toLowerCase() + '_11_4').removeClass('green')
					$('#' + data1[i].tag_id.toLowerCase() + '_11_5').removeClass('green')
					// $('#' + data1[i].tag_id.toLowerCase() + '_1').css('fill', 'red')
					// $('#' + data1[i].tag_id.toLowerCase() + '_11_1').css('fill', '#ccc')
					// $('#' + data1[i].tag_id.toLowerCase() + '_11_2').css('fill', '#ccc')
					// $('#' + data1[i].tag_id.toLowerCase() + '_11_3').css('fill', '#ccc')
					// $('#' + data1[i].tag_id.toLowerCase() + '_11_4').css('fill', '#ccc')
					// $('#' + data1[i].tag_id.toLowerCase() + '_11_5').css('fill', '#ccc')
					// $('#' + data1[i].tag_id.toLowerCase() + '_12_1').css('fill', '#ccc')
					// $('#' + data1[i].tag_id.toLowerCase() + '_12_2').css('fill', '#ccc')
					// $('#' + data1[i].tag_id.toLowerCase() + '_12_3').css('fill', '#ccc')
					// $('#' + data1[i].tag_id.toLowerCase() + '_12_4').css('fill', '#ccc')
					// $('#' + data1[i].tag_id.toLowerCase() + '_12_5').css('fill', '#ccc')
					// $('#' + data1[i].tag_id.toLowerCase() + '_13_1').css('fill', '#ccc')
					// $('#' + data1[i].tag_id.toLowerCase() + '_13_2').css('fill', '#ccc')
					// $('#' + data1[i].tag_id.toLowerCase() + '_13_3').css('fill', '#ccc')
					// $('#' + data1[i].tag_id.toLowerCase() + '_13_4').css('fill', '#ccc')
					// $('#' + data1[i].tag_id.toLowerCase() + '_13_5').css('fill', '#ccc')
					
				} else {
					console.log("elseee fault");

				}

			}
			else if (data1[i].status_type == 'WAGON') {
				
				if (data1[i].value == true) {
					$('#' + data1[i].tag_data).css('fill','limegreen')
					
					
				} else {
					$('#' + data1[i].tag_data).css('fill','#ccc')

				}

			}


			else {
				// console.log("sach hai***************************");
			}
		}
            for(var j= 0; j<data2.length; j++){
				if (data2[j].status_type == 'SPEED') {
					$('#' + data2[j].tag_id.toLowerCase() + '_speed').html(data2[j].value)
					$('#' + data2[j].tag_id.toLowerCase() + '_spd').html(data2[j].value)
					
				}
				else if (data2[j].status_type == 'V') {
					$('#' + data2[j].tag_data).html(data2[j].value)
					
				}
				else if (data2[j].status_type == 'I') {
					$('#' + data2[j].tag_data).html(data2[j].value)
					
				}
			}
			for(var k= 0; k<data3.length; k++){
				if (data3[k].status_type == 'COUNT') {
					$('#' + data3[k].tag_data).html(data3[k].value)
				}
			}
		},
		error: function (data) {
			console.log(data)
			if(data.status == 500){
				//setTimeout("window.location=''",3000);
			}
			$(".toasts").html('<div class="jam">Oops! PLC ran into an eroor.</div>')
		},
		timeout: 3000,
    });
}, 4000);